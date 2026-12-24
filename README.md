# Codex Game Studios

> "It ain't perfect, but it's honest work." (｀・ω・´)ゞ

<p align="center">
  <a href="README.zh-TW.md">🇹🇼 繁中</a> · <a href="README.en.md">🇺🇸 English</a> · <a href="README.ja.md">🇯🇵 日本語</a>
</p>

This repo is a Codex-first game-dev studio shell with routing, waves, monitors, and clean handoffs.

## Start Here

- If you already know what you want, just ask the AI directly.
- If you do not know the right command, Codex can infer the next safe workflow.
- If you want the full studio flow, start with `/start`.

## Install

1. Open the repo: `https://github.com/Gale0418/Codex-Game-Studios`
2. To install the local Skill and plugin package, run `python scripts/install.py`
3. Restart Codex so it rescans skills and plugins
4. Start a new session with `/start`


## Use

- `Please use the codex-game-studios skill to review this project.`
- `Use the studio workflow to inspect this game.`
- `Decide whether this task needs parallel agents.`
- `Please let the AI infer the next safe workflow.`

## Notes

- This pack was adapted from the Claude Game Studio concept and structure, then reorganized for Codex.
- If something feels unclear, let the AI choose the next safe lane.
- Fast Entry: read the target workspace `AGENTS.md` only when present, then `SKILL.md`, then `references/codex-first.md`, and route to one workflow.

## License

- MIT License
- See [LICENSE](LICENSE)

## OVERLORD — research and empirical QA

Opt in with `/overlord` for bounded research and adversarial verification, or use `/prototype-arena`, `/visual-lab`, `/empirical-verify`, `/invariant-check`, `/adversarial-playtest`, `/stress-swarm` and `/replay-seed` individually. Commands are Skill routing intents, not guarantees of native host slash commands. Keep normal work lightweight. See [operating model](references/overlord/operating-model.md) and [adapter protocol](references/overlord/empirical-protocol.md). Real game verification requires a project-specific adapter or browser/engine runner; the demo is not a test of your game. No external/live-service load tests.

## Skill maintenance

[Check and verify a release](SKILL-MAINTENANCE.md), then use the studio installer to apply it.

## WORLD WALKER — lived-world exploration

Use `/world-walker` (a Skill routing intent) to discover lifeless-world, spatial and causal gaps with dynamically selected experts. 19 original expert cards, including novelist and artist, load only on demand. Separate imagined scenarios from actual build evidence; prefer player-visible impact and minimal complexity. See [expert index](references/world-walker/README.md), [field protocol](references/world-walker/field-protocol.md), and [synthetic example](examples/world-walker/README.md). Implementation remains approval-bound and uses existing studio verification.

## DISCOVERY PACING — open-world curiosity

When an open world looks grand but offers little player-led discovery, route through the existing WORLD WALKER and [Discovery Pacing Audit](references/world-walker/discovery-pacing.md). Sample real traversal routes and reward meaningful curiosity with landmarks, clues, reveals and purposeful quiet—not uniformly spaced loot or a universal 40-second rule. Approved level edits and verification use existing studio lanes.
