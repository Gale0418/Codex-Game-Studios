#!/usr/bin/env python3
"""Run the same studio contract on Windows and POSIX."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
import unittest

import generate_dispatch_manifest as registry

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = (
    "test_product_polish.py", "test_design_mechanics.py", "test_world_proverbs.py",
    "test_diegetic_strategy.py", "test_overlord_runner.py", "test_world_walker.py",
    "test_studio_properties.py",
)
RULES = "src design game-rules ui-ux qa-regression tests docs persistence release runtime-production assets"
HOOKS = "session-start pre-tool-use post-tool-use pre-compact stop subagent-start"
PLUGIN = (".codex-plugin/plugin.json", "skills/codex-game-studios/SKILL.md")


def required_files(personal=False):
    yield from (
        "SKILL.md", "README.md", "README.en.md", "README.ja.md", "README.zh-TW.md",
        "scripts/install.py", "scripts/swarm_runner.py", "scripts/skill_update.py",
        "scripts/generate_dispatch_manifest.py", "scripts/validate_studio.py",
        "references/command-registry.md", "references/workflow-entry-contract.md",
        "references/command-entry-contract.md", "references/approval-protocol.md",
        "references/governance-map.md", "runtime/dispatch-manifest.md",
        "runtime/session-lifecycle.md", "runtime/execution-policy.md",
        "production/state-schema.md", "commands/index.md", "agents/openai.yaml",
        "assets/icon-small.svg", "assets/logo-large.svg", ".github/workflows/validate-studio.yml",
        ".claude/settings.json", ".claude/settings.macos.json", ".claude/settings.windows.json",
        ".claude/docs/coordination-rules.md", ".claude/docs/agent-coordination-map.md",
        ".claude/docs/workflow-catalog.yaml", ".claude/hooks/README.md",
    )
    if not personal:
        yield from PLUGIN
    for suffix in ("sh", "ps1", "cmd"):
        yield f"scripts/validate_studio.{suffix}"
        yield f".claude/statusline.{suffix}"
        for hook in HOOKS.split():
            yield f".claude/hooks/{hook}.{suffix}"
    for folder in ("references/path-rules", ".claude/rules"):
        for rule in RULES.split():
            yield f"{folder}/{rule}.md"
    for filename in CONTRACTS:
        yield f"tests/{filename}"


def problems(root, personal=False):
    for name in required_files(personal):
        if not (root / name).is_file():
            yield f"missing required file: {name}"
    docs = [root / "SKILL.md", root / "README.md", root / "AGENTS.md"]
    for name in ("commands", "references", "workflows"):
        docs.extend((root / name).rglob("*"))
    templates = set()
    for path in docs:
        if path.is_file():
            data = path.read_bytes()
            if b"/Volumes/MyGame/codex-game-studios/" in data:
                yield f"legacy absolute links found: {path}"
            if path.suffix == ".md" and path != root / "README.md":
                templates.update(re.findall(rb"templates/[A-Za-z0-9._-]+", data))
    for ref in sorted(templates):
        name = ref.decode("ascii")
        if not (root / name).is_file():
            yield f"missing template reference: {name}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--personal", action="store_true", help="validate a personal Skill without plugin wrappers")
    args = parser.parse_args()
    errors = list(problems(ROOT, args.personal))
    if errors:
        for error in errors:
            print("VALIDATION_FAIL:", error, file=sys.stderr)
        return 1
    if registry.main(["--root", str(ROOT), "--check"]):
        print("VALIDATION_FAIL: command-registry.md is out of sync", file=sys.stderr)
        return 1
    tests = ROOT / "tests"
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    suites = CONTRACTS if args.personal else (*CONTRACTS, "test_e2e_smoke.py", "test_registry_sync.py")
    for filename in suites:
        group = loader.discover(str(tests), pattern=filename)
        if not group.countTestCases():
            print("VALIDATION_FAIL: no tests in", filename, file=sys.stderr)
            return 1
        suite.addTests(group)
    if not unittest.TextTestRunner().run(suite).wasSuccessful():
        return 1
    print("VALIDATION_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
