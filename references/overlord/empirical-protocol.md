# Empirical verification and adapters

## Gate semantics

PASS = observed acceptance criteria met on the identified build, FAIL = observed defect, BLOCKED = missing access/tool/budget, NOT ASSESSED = check not run or evidence inadequate. Mandatory BLOCKED/NOT ASSESSED prevents an overall PASS. Keep raw logs/screenshots, actual commands and exit status. Never confuse framework structural validation with game execution, or finite random tests with mathematical proof. Independent reviewers inspect actual artifacts, not just filenames.

## Engine-neutral seeded runs

scripts/swarm_runner.py executes a trusted local adapter process for each case, passing one JSON case on stdin. The adapter must exercise real game code and return JSON on stdout with an explicit check boolean for each required ID. Case input contains seed, case_id, policy and optional actions. Adapter output contains checks, optional state_digest, required nonempty actions (actual trace) and optional metrics. Save/load and replay tests should capture fixed-step inputs and external state; a seed alone cannot guarantee deterministic network timing. Runner retains requests, stdout, stderr, status, elapsed time and failures. Never run untrusted adapters or target external/live services. Only an explicitly configured project adapter measures game behavior; the bundled sample is a demonstration, not game verification.

Example (from the studio installation directory, local demo):

    python scripts/swarm_runner.py run --cases 100 --jobs 2 --seed 42 --check conservation --check bounds --out evidence/demo -- python examples/overlord/demo_adapter.py

Replay an existing case using the same adapter and required check IDs:

    python scripts/swarm_runner.py replay --case evidence/demo/replay/000000.json --out evidence/replay --check conservation --check bounds -- python examples/overlord/demo_adapter.py

## Browser evidence

For a real Web game, start its local server and use the target project's installed Playwright. Run scripts/browser_evidence.mjs with a JSON spec (see examples/overlord/browser-spec.json); set PLAYWRIGHT_MODULE to a resolved module path if the studio install cannot resolve the project's dependency. Provide explicit meaningful actions and assertions, screenshot names, and viewport. The harness captures runtime errors and raw screenshots and does not rate aesthetics. Inspect them independently. Without browser/driver/dependency, report BLOCKED. A real GPU and representative settings are needed for performance certification; headless FPS is not equivalent.

## Permanent regression

Capture the failure first; reproduce before fix; reduce trace if possible without changing failure; add test with a failing-before/passing-after demonstration; retain original and minimized input. Use held-out seeds not used for tuning. Store artifact references and build identity in the ledger. Separate crash, timeout, assertion failure, malformed output, and missing capability. Keep fixture data non-sensitive.
The runner enforces required check IDs, strict booleans, exact supplied replay actions, direct-child timeout, campaign deadline and retained log limit. Adapter processes are trusted, not sandboxed: run in an isolated environment with OS-level process/network/storage limits for hostile or descendant processes. The output cap is polled during execution and truncated on termination, not a hard OS disk quota. See examples/overlord/README.md. Never treat a toy demonstration or a sampled PASS as proof about another game.
