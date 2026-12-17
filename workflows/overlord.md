# Overlord

## Purpose

- Orchestrate a high-intensity research/QA campaign without breaking existing studio control.

## Goal

- Deliver evidence-based results within the approved budget.

## Trigger

- Use to coordinate bounded research and adversarial verification.

## Primary lane

- `control-plane`
- `creative-director`
- `qa-lead`

## Inputs

- Target workspace instructions, game brief, build identity, acceptance criteria, environment and approved time/compute budget.
- Existing tests, baseline and evidence where available.

## Steps

1. Read references/overlord/operating-model.md and references/overlord/empirical-protocol.md. Select profile, risks, required checks, budget and explicit stop criteria; respect workspace AGENTS.md and approvals.
2. Route discovery to /prototype-arena and /visual-lab only when necessary. Dispatch disjoint lanes in waves, at most the runtime-supported and approved six-slot cap; reserve independent QA/integration and close agents promptly.
3. Route correctness to /invariant-check, /adversarial-playtest, /stress-swarm and /replay-seed as relevant. Use ordinary scripts for repeated cases; retain evidence and all failures.
4. Run /empirical-verify independently at each gate. Fix and retest required failures within budget; checkpoint between waves. If budget or tools are exhausted, report BLOCKED/NOT ASSESSED instead of claiming completion.

## Outputs

- Profile, wave checkpoints, experiments, evidence ledger, selected changes, residual risks and explicit verdict.
- Findings, risks, files, recommended next step, checkpoint and monitor notes.

## Exit criteria

- All required criteria have observed passing evidence; otherwise return blocked/incomplete without pretending success.

## Template

- `templates/overlord-evidence.md`
