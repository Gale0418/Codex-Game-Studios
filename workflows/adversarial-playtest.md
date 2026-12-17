# Adversarial Playtest

## Purpose

- Find dominant or degenerate strategies before release.

## Goal

- Deliver evidence-based results within the approved budget.

## Trigger

- Use to simulate competing play styles and detect boring exploits.

## Primary lane

- `game-designer`
- `ai-programmer`
- `qa-regression`

## Inputs

- Target workspace instructions, game brief, build identity, acceptance criteria, environment and approved time/compute budget.
- Existing tests, baseline and evidence where available.

## Steps

1. Define a measurable intended player loop, objective and fairness constraints. Separate bot simulation from human play; operate only against authorized local/test environments.
2. Implement diverse policies (random, greedy, cautious, camper, explorer, speedrunner, resource hoarder, adversarial boundary tester) with recorded policy and fixed seeds; use scripts/swarm_runner.py or native simulation with appropriate run budget.
3. Compare outcome distribution, win rate, time-to-goal, actions per decision, strategy diversity and exploit traces. A strong strategy is not automatically a bug; distinguish skillful depth from low-risk repetitive dominance.
4. Make targeted tuning or systemic changes, use independent held-out seeds and human playtests, preserve counterexamples as regressions.

## Outputs

- Policy definitions, run counts, distributions, strategy traces, repair decisions, human-play status.
- Findings, risks, files, recommended next step, checkpoint and monitor notes.

## Exit criteria

- All required exploit checks pass or remain blockers; enjoyment remains NOT ASSESSED until human play.

## Template

- `templates/overlord-evidence.md`
