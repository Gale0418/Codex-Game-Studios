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
2. Implement diverse policies (random, greedy, cautious, camper, explorer, speedrunner, resource hoarder, adversarial boundary tester) with recorded policy and fixed seeds; use scripts/swarm_runner.py or native simulation with appropriate run budget. For **「最無聊但最有效的過關方式」** or strategy collapse, load `references/overlord/boring-path-audit.md`: compare intended play, cheap/boring optimal play and a distinct creative route, including AFK, one-button spam, corner-camping, safe farming or reset loops only where relevant.
3. For a game that promises sustained replayability, optionally load `references/design-mechanics/long-horizon-replayability.md` to check meaningful build/route variation across actual sessions; for risky rewards, load `references/design-mechanics/risk-reward-gate.md` to compare safe/risky strategies. Compare outcome distribution, win rate, time-to-goal, actions per decision, strategy diversity and exploit traces. Distinguish actual reward-per-active-minute from reward-per-wall-minute, test counterexamples and scenario breadth, and label imagined vs observed play. A strong strategy is not automatically a bug: honor intentional idle/automation, low-stress accessibility and high-skill mastery; distinguish legitimate choice from unintended low-risk repetitive dominance.
4. For a bank-or-push progression loop, use `references/design-mechanics/bank-or-push.md` to challenge both always-bank and always-push bot policies at changing cargo/skill states; preserve real reasons to cash out, and do not overfit a single probability. Choose to preserve, improve competing routes, tune incentives or fix a confirmed exploit; avoid punitive grind and removing creative play. Make only approved targeted changes, use independent held-out seeds and human playtests, and preserve verified counterexamples as regressions.

For player-inferred risk forks, use `references/design-mechanics/diegetic-strategy-design.md`: verify branch availability, one-shot exit consumption, cleared no-respawn return, real loot settlement, death/save/load and no duplicated loot with isolated fixtures. Player interpretation still requires unprimed human observations.

## Outputs

- Policy definitions, run counts, distributions, strategy traces, repair decisions, human-play status.
- Findings, risks, files, recommended next step, checkpoint and monitor notes.

## Exit criteria

- All required exploit checks pass or remain blockers; enjoyment remains NOT ASSESSED until human play.

## Template

- `templates/overlord-evidence.md`
