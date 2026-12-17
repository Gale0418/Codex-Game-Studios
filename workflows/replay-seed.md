# Replay Seed

## Purpose

- Capture deterministic counterexamples without losing evidence.

## Goal

- Deliver evidence-based results within the approved budget.

## Trigger

- Use to retain and rerun a failing seed and action trace.

## Primary lane

- `qa-regression`
- `gameplay-programmer`
- `integration`

## Inputs

- Target workspace instructions, game brief, build identity, acceptance criteria, environment and approved time/compute budget.
- Existing tests, baseline and evidence where available.

## Steps

1. Record engine/build version, adapter version, seed, initial state, ordered inputs/ticks and environment. Keep raw failure artifacts; never overwrite the first failing run.
2. Run scripts/swarm_runner.py replay with the saved case and explicit trusted adapter command. Compare current result, assertions and state digest against the prior run; flag nondeterminism rather than hiding it.
3. Minimize failing operations with a project-specific shrinker or manual delta debugging while preserving the failure; record original and reduced case.
4. Add the minimal reproducer to permanent regression tests; demonstrate pre-fix failure and post-fix success, plus nearby held-out seeds.

## Outputs

- Replay case JSON, logs, before/after results, regression test path.
- Findings, risks, files, recommended next step, checkpoint and monitor notes.

## Exit criteria

- Failure reproduced or explicitly nondeterministic/blocked; fix not accepted without observed regression evidence.

## Template

- `templates/overlord-evidence.md`
