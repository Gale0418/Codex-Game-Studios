# Stress Swarm

## Purpose

- Exercise failure modes with ordinary simulation rather than expensive LLMs.

## Goal

- Deliver evidence-based results within the approved budget.

## Trigger

- Use to run bounded seeded stress cases and performance experiments.

## Primary lane

- `performance-analyst`
- `qa-regression`
- `integration`

## Inputs

- Target workspace instructions, game brief, build identity, acceptance criteria, environment and approved time/compute budget.
- Existing tests, baseline and evidence where available.

## Steps

1. Choose the local or explicitly authorized isolated test target, hardware, engine, resolution, graphics quality, seed set, limits and stop conditions. Never direct load at a public or production service.
2. Use scripts/swarm_runner.py run with an explicit adapter, required check IDs, bounded jobs, case count and timeout. Increase 100 -> 1,000 -> 10,000 only if justified; retain every failure and partial result. Case count is not simultaneous connections.
3. Measure cold/warm runs, frame time percentiles, CPU/GPU, memory and scene load under identical visual conditions. Headless measurements are not physical GPU performance certification.
4. Fix measured bottlenecks, do not delete code to meet an arbitrary quota or reduce required visual quality. Rerun failure seeds and matched benchmark; report timeout, crash and unexecuted cases separately.

## Outputs

- Run manifest, per-case results, failure artifacts, measured performance and remaining risks.
- Findings, risks, files, recommended next step, checkpoint and monitor notes.

## Exit criteria

- Budget and evidence match target; no unreported failures or missing cases. STOP/BLOCKED on resource or environment limit.

## Template

- `templates/overlord-evidence.md`
