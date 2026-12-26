# Codex Game Studios

> "It ain't perfect, but it's honest work." (￣▽￣)ゞ

<p align="center">
  <a href="README.md">🇺🇸 English</a> · <a href="README.zh-TW.md">🇹🇼 繁中</a> · <a href="README.ja.md">🇯🇵 日本語</a>
</p>

This is a Codex-first game studio shell for routing, wave-based work, monitoring, and clean handoffs.

## Start Here

- If you already know the task, just give it to the AI directly.
- If you do not know which command to use, let Codex infer the next safe workflow.
- If you want the full studio flow, start with `/start`.

## Install

1. Open this repo: `https://github.com/Gale0418/Codex-Game-Studios`
2. Install it as a Codex skill
3. If you do not have an installer, copy the folder into `~/.codex/skills/codex-game-studios/`
4. Restart Codex so it rescans skills
5. Start a new session with `/start`

## How to Use

- `Please use the codex-game-studios skill to review this project.`
- `Use the studio workflow to inspect this game.`
- `Decide whether this task needs parallel agents.`
- `Please let the AI infer the next safe workflow.`

## Optional product polish

Use `/team-polish` and the [Product Excellence / Full Capability extension](references/product-polish.md) for explicit final refinement. Keep ordinary fixes lightweight.

## Notes

- This pack was adapted from the Claude Game Studio concept and structure, then reorganized for Codex.
- If something feels unclear, let the AI choose the next safe lane.
- Fast Entry: read the target workspace `AGENTS.md` only when present, then `SKILL.md`, then `references/codex-first.md`, and route to one workflow.

## License

- MIT License
- See [LICENSE](LICENSE)

## OVERLORD — research and empirical QA

Opt in with `/overlord` for bounded research and adversarial verification, or use `/prototype-arena`, `/visual-lab`, `/empirical-verify`, `/invariant-check`, `/adversarial-playtest`, `/stress-swarm` and `/replay-seed` individually. Commands are Skill routing intents, not guarantees of native host slash commands. Keep normal work lightweight. See [operating model](references/overlord/operating-model.md) and [adapter protocol](references/overlord/empirical-protocol.md). Real game verification requires a project-specific adapter or browser/engine runner; the demo is not a test of your game. No external/live-service load tests.

## Designer-only proverb principles

The global proverb atlas is an authoring resource, not a player guide. [Diegetic Strategy Cues](references/design-mechanics/diegetic-strategy-design.md) uses environmental clues, safe paths and learnable world consequences to convey choice without spoiling the reward or idiom.

## Game Design Mechanics

Optional [162-item curated idiom/proverb atlas](references/design-mechanics/idiom-atlas.md) and [Risk–Reward Gate](references/design-mechanics/risk-reward-gate.md), with mining, boss readability, long-horizon replay and pixel-art audits. Twelve phrases have individually checked official dictionary links; most are labeled not individually checked. No new native commands or required game mechanics.

## Shared world proverb strategies

[38 multilingual candidates](references/design-mechanics/world-proverbs.md), linked with the existing Chinese atlas by [one 14-family taxonomy](references/design-mechanics/global-strategy-index.json). 25 have checked language/sense sources, 13 await verification. [Bank-or-Push](references/design-mechanics/bank-or-push.md) shows adventure and cash-out are often correct at different stages, not contradictory.

## WORLD WALKER — lived-world exploration

Use `/world-walker` for evidence-tagged world discovery. Select only relevant lenses from the [19 expert cards](references/world-walker/README.md), then hand approved work to existing studio verification. No compulsory full simulation or native slash-command guarantee.
