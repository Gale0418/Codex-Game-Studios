#!/usr/bin/env node
// Explicit local browser evidence; use the target project's installed Playwright.
import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";

const [specPath, out] = process.argv.slice(2);
if (!specPath || !out) {
  console.error("Usage: node browser_evidence.mjs SPEC.json NEW_OUTPUT_DIRECTORY");
  process.exit(2);
}
await fs.mkdir(out, { recursive: false }); // preserve prior evidence; no overwrite
const report = { schema: 1, verdict: "BLOCKED", phases: [], errors: [], human_play: "NOT PLAYED" };
const save = async () => fs.writeFile(path.join(out, "report.json"), JSON.stringify(report, null, 2) + "\n");
let browser;
let failed = false;
const safeUrl = (url) => {
  const u = new URL(url);
  return ["http:", "https:"].includes(u.protocol) &&
    ["localhost", "127.0.0.1", "[::1]"].includes(u.hostname) &&
    !u.username && !u.password;
};
const timeout = 10000;
try {
  const spec = JSON.parse(await fs.readFile(specPath, "utf8"));
  if (!safeUrl(spec.url)) throw new Error("only explicit loopback HTTP(S) URLs are supported");
  if (!Array.isArray(spec.phases) || !spec.phases.length || spec.phases.length > 50)
    throw new Error("provide 1..50 phases");
  if (!spec.phases.some(p => p.actions?.length && p.assertions?.some(a => a.kind !== "visible")))
    throw new Error("require at least one phase with actions and a game-specific state assertion");
  for (const p of spec.phases) {
    if (!/^[a-zA-Z0-9_-]{1,60}$/.test(p.id) || !Array.isArray(p.actions) || p.actions.length > 50 ||
        !Array.isArray(p.assertions) || !p.assertions.length || p.assertions.length > 50)
      throw new Error("invalid phase id/actions/assertions");
  }
  if (new Set(spec.phases.map(p => p.id)).size !== spec.phases.length)
    throw new Error("duplicate phase IDs");
  const viewport = spec.viewport ?? { width: 1280, height: 720 };
  if (![viewport.width, viewport.height].every(v => Number.isInteger(v) && v >= 200 && v <= 3840))
    throw new Error("viewport must be within 200..3840");
  report.spec = spec;
  report.environment = { node: process.version, platform: process.platform, arch: process.arch, viewport };
  const moduleName = process.env.PLAYWRIGHT_MODULE;
  const pw = await import(moduleName ? pathToFileURL(path.resolve(moduleName)).href : "playwright");
  browser = await (pw.chromium ?? pw.default?.chromium).launch({ headless: true, timeout });
  const context = await browser.newContext({ viewport, serviceWorkers: "block" });
  const page = await context.newPage();
  page.setDefaultTimeout(timeout);
  page.on("pageerror", e => report.errors.push({ type: "pageerror", message: String(e) }));
  page.on("console", msg => {
    if (msg.type() === "error") report.errors.push({ type: "console", message: msg.text() });
  });
  // Avoid accidentally using production/CDN services for an isolated test.
  await context.route("**/*", route => {
    const url = route.request().url();
    return safeUrl(url) || url.startsWith("data:") || url.startsWith("blob:") ? route.continue() : route.abort();
  });
  const response = await page.goto(spec.url, { waitUntil: "domcontentloaded", timeout });
  if (!response?.ok() || !safeUrl(page.url())) throw new Error("local game did not load successfully");
  for (const phase of spec.phases) {
    const record = { id: phase.id, assertions: [], actions: [], screenshot: null };
    report.phases.push(record);
    try {
      for (const action of phase.actions) {
        if (action.kind === "click") await page.locator(action.selector).click();
        else if (action.kind === "press") await page.keyboard.press(action.key);
        else if (action.kind === "fill") await page.locator(action.selector).fill(action.value);
        else if (action.kind === "waitVisible") await page.locator(action.selector).waitFor({ state: "visible" });
        else throw new Error("unsupported action kind: " + action.kind);
        record.actions.push(action);
      }
      for (const check of phase.assertions) {
        const locator = page.locator(check.selector);
        const deadline = performance.now() + timeout;
        let observed;
        // A visible element may still show the previous simulation tick.
        do {
          const remaining = Math.ceil(deadline - performance.now());
          if (remaining <= 0) break;
          if (check.kind === "visible") observed = await locator.isVisible();
          else if (check.kind === "text") observed = await locator.innerText({ timeout: remaining });
          else if (check.kind === "attribute") observed = await locator.getAttribute(check.name, { timeout: remaining });
          else if (check.kind === "count") observed = await locator.count();
          else throw new Error("unsupported assertion kind: " + check.kind);
          if (observed === check.expected) break;
          await new Promise(resolve => setTimeout(resolve, Math.min(50, deadline - performance.now())));
        } while (performance.now() < deadline);
        const pass = observed === check.expected;
        record.assertions.push({ ...check, observed, pass });
        if (!pass) failed = true;
      }
    } catch (e) {
      record.error = String(e);
      failed = true;
    } finally {
      try {
        const name = phase.id + ".png";
        await page.screenshot({ path: path.join(out, name), timeout });
        record.screenshot = name;
      } catch (e) {
        record.screenshot_error = String(e);
        failed = true;
      }
      await save();
    }
  }
  if (report.errors.length) failed = true;
  report.verdict = failed ? "FAIL" : "PASS";
  report.limitations = ["Automated DOM assertions and screenshots only; inspect visual artifacts independently.",
    "Headless browser does not certify physical GPU performance or human enjoyment.",
    "External HTTP(S) resources are blocked; use local fixtures."];
} catch (error) {
  report.errors.push({ type: "setup_or_execution", message: String(error) });
  report.verdict = report.phases.length ? "FAIL" : "BLOCKED";
} finally {
  try { if (browser) await browser.close(); }
  catch (e) { report.errors.push({ type: "close", message: String(e) }); report.verdict = "FAIL"; }
  await save();
}
console.log(JSON.stringify(report));
process.exit(report.verdict === "PASS" ? 0 : report.verdict === "FAIL" ? 1 : 2);
