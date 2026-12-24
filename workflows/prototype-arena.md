# Prototype Arena

## Purpose

- Build and compare independent small playable hypotheses.

## Goal

- Deliver evidence-based results within the approved budget.

## Trigger

- Use to compare playable variants under matched constraints.

## Primary lane

- `prototyper`
- `game-designer`
- `qa-regression`

## Inputs

- Target workspace instructions, game brief, build identity, acceptance criteria, environment and approved time/compute budget.
- Existing tests, baseline and evidence where available.

## Steps

1. Declare decision criteria, baseline, fixed scope, candidate budget and disjoint scratch paths. Use 2–5 variants only if the budget warrants it; do not make 5 complete games.
2. Generate genuinely different player decisions, not cosmetic clones. For optional idiom-inspired choices or mining risk, consult `references/design-mechanics/README.md` and compare meaningful alternatives (safe, risky and distinct skill-based route) without forcing a boss, loot chest or gambling mechanic. For three independent two-level factors use L4 only as a screening design; use replicated seeds, note confounded interactions, and validate the chosen combination separately.
3. Boot and play each variant with identical input/seed scenarios, retain screenshots and measurements, and collect human feedback on fun. Blind labels where practical.
4. Rank against criteria fixed before testing; state evidence gaps and uncertainty. Keep viable alternatives in commits or branches; integrate the winner only with authorization.

## Outputs

- Candidate artifacts, comparison matrix, evidence paths, human-play status, recommendation.
- Findings, risks, files, recommended next step, checkpoint and monitor notes.

## Exit criteria

- At least two runnable candidates compared or explicit NOT ASSESSED; no winner claimed solely from design prose.

## Template

- `templates/overlord-evidence.md`
