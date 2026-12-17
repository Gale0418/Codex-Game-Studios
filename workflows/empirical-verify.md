# Empirical Verify

## Purpose

- Require observable evidence of actual gameplay and behavior.

## Goal

- Deliver evidence-based results within the approved budget.

## Trigger

- Use to boot, interact with and inspect a game.

## Primary lane

- `qa-lead`
- `qa-regression`
- `integration`

## Inputs

- Target workspace instructions, game brief, build identity, acceptance criteria, environment and approved time/compute budget.
- Existing tests, baseline and evidence where available.

## Steps

1. Identify the exact build, executable or local URL, target engine, environment and acceptance criteria. Record baseline and the actual start-to-finish path; use project's real test tools.
2. For browser games use scripts/browser_evidence.mjs when Playwright is installed and configured, or the project's existing browser runner. For engine games execute their actual test/export/play commands. Do not substitute a compile or headless startup for gameplay.
3. Exercise meaningful actions, assert game-specific state changes, capture screenshots at critical transitions and preserve raw console/error logs. Test negative paths, narrow viewport and accessibility where relevant.
4. Have an independent reviewer inspect raw artifacts against each criterion, including visual screenshots. Report PASS, FAIL, BLOCKED or NOT ASSESSED per criterion; never infer human fun from bots.

## Outputs

- Build identity, command and exit status, evidence files, verdict per criterion, residual risks.
- Findings, risks, files, recommended next step, checkpoint and monitor notes.

## Exit criteria

- All required checks actually pass; any failed or unavailable mandatory check blocks completion.

## Template

- `templates/overlord-evidence.md`
