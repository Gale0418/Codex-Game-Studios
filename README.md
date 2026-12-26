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

## Optional product polish

Invoke `/team-polish` for the existing refinement lane. Explicit `/product-excellence` (semantic shorthand) selects the four cumulative passes, and `盡可能把你所有能力都用上` selects the full-capability overlay for the current lane. See [game product polish](references/product-polish.md). No new native command or task system.

## Notes

- This pack was adapted from the Claude Game Studio concept and structure, then reorganized for Codex.
- If something feels unclear, let the AI choose the next safe lane.
- Fast Entry: read the target workspace `AGENTS.md` only when present, then `SKILL.md`, then `references/codex-first.md`, and route to one workflow.

## License

- MIT License
- See [LICENSE](LICENSE)

## OVERLORD — research and empirical QA

Opt in with `/overlord` for bounded research and adversarial verification, or use `/prototype-arena`, `/visual-lab`, `/empirical-verify`, `/invariant-check`, `/adversarial-playtest`, `/stress-swarm` and `/replay-seed` individually. Commands are Skill routing intents, not guarantees of native host slash commands. Keep normal work lightweight. See [operating model](references/overlord/operating-model.md) and [adapter protocol](references/overlord/empirical-protocol.md). Real game verification requires a project-specific adapter or browser/engine runner; the demo is not a test of your game. No external/live-service load tests.

## Boring Path Red Team

Use the existing `/adversarial-playtest` with [boring-path audit](references/overlord/boring-path-audit.md) to search for the lowest-effort, least-interesting way to win: AFK, spam, camping, repetitive farming, shortcutting the core loop or reset abuse. Compare actual seeded runs against intended play and legitimate mastery, avoid penalizing accessibility/idle/optimization genres, and preserve human-fun uncertainty. See [synthetic case](examples/overlord/boring-path-case.md).

## Skill maintenance

[Check and verify a release](SKILL-MAINTENANCE.md), then use the studio installer to apply it.

## Hidden proverbs, diegetic choices

The 200 Chinese/world proverbs are **designer-only** mechanics references, never automatic player-facing instructions. Use [Diegetic Strategy Cues](references/design-mechanics/diegetic-strategy-design.md): an ominous gate, safe cleared return path or familiar one-use teleport let a player infer their options without a forced menu or a proverb. Teach meaningful irreversible consequences through world grammar and accessible cues. The [ominous-gate example](examples/design-mechanics/ominous-gate.md) is synthetic, not a real playtest.

## Game Design Mechanics — 162 idioms/proverbs and risk–reward

Use the optional [Game Design Mechanics toolkit](references/design-mechanics/README.md) to translate a curated **162** Chinese idioms, sayings and classical maxims (not all Chinese idioms) into player decisions, including proportional high-risk/high-reward, retreat, long-term resources, exploration, cooperation and unexpected reversals. Includes mining-feel, boss-readability, long-horizon replayability and pixel-perfect audits; choose fitting cards and test in real builds. Only 12 idiom wordings have individually checked official dictionary links so far; others are marked pending. No extra commands, all-idiom claims or live game changes.

## World Proverb Mechanics — complementary decisions

The [world proverb atlas](references/design-mechanics/world-proverbs.md) adds 38 original-language candidates (25 phrase/sense source-checked, 13 marked pending), linked to the existing 162 Chinese entries through [one 14-family global taxonomy](references/design-mechanics/global-strategy-index.json). Each records language, documented wording/source, core principle, player decision, failure risk and **contextual complementary** relationships, not artificial opposing slogans. See [Bank-or-Push](references/design-mechanics/bank-or-push.md): the same player can take a risk first and intelligently cash out later. Game-show point values are synthetic, with no real-money wagering.

## WORLD WALKER — lived-world exploration

Use `/world-walker` (a Skill routing intent) to discover lifeless-world, spatial and causal gaps with dynamically selected experts. 19 original expert cards, including novelist and artist, load only on demand. Separate imagined scenarios from actual build evidence; prefer player-visible impact and minimal complexity. See [expert index](references/world-walker/README.md), [field protocol](references/world-walker/field-protocol.md), and [synthetic example](examples/world-walker/README.md). Implementation remains approval-bound and uses existing studio verification.

## DISCOVERY PACING — open-world curiosity

When an open world looks grand but offers little player-led discovery, route through the existing WORLD WALKER and [Discovery Pacing Audit](references/world-walker/discovery-pacing.md). Sample real traversal routes and reward meaningful curiosity with landmarks, clues, reveals and purposeful quiet—not uniformly spaced loot or a universal 40-second rule. Approved level edits and verification use existing studio lanes.
