# Invariant Check

## Purpose

- Express safety and progress contracts as executable properties.

## Goal

- Deliver evidence-based results within the approved budget.

## Trigger

- Use to test game rules and search counterexamples.

## Primary lane

- `systems-designer`
- `qa-regression`
- `architecture`

## Inputs

- Target workspace instructions, game brief, build identity, acceptance criteria, environment and approved time/compute budget.
- Existing tests, baseline and evidence where available.

## Steps

1. Derive explicit invariants from GDD and authority boundaries: ownership/unique IDs, conservation with named sources and sinks, legal transitions, bounds, finite values, progress and save/load consistency. Name assumptions and valid exceptions.
2. Implement assertions in the real model/engine adapter, use generated sequences with boundary values and hostile ordering. Use scripts/swarm_runner.py run for seeded cases or a project-native property test library.
3. Keep original failures, traces and seeds; minimize counterexamples. Distinguish sampled tests from exhaustive finite-state exploration or actual formal proof.
4. Repair root causes, ensure new regression fails on the broken version and passes on the fix, then verify with held-out seeds.

## Outputs

- Invariant specification, executable checks, coverage, counterexamples, proof scope or limitations.
- Findings, risks, files, recommended next step, checkpoint and monitor notes.

## Exit criteria

- No known mandatory invariant failures; report untested states and assumptions. Never call sampled success a proof.

## Template

- `templates/overlord-evidence.md`
