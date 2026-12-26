---
name: codex-game-studios
description: Use for Codex-first game project work that needs routing, parallel agents, QA, or release checks.
metadata:
  version: 0.2.0
---

# Codex Game Studio

Use this skill for Codex-first game-dev work that needs routing, parallel agents, or explicit verification.

## Fast Entry

`AGENTS.md` (if the target workspace provides it) -> `SKILL.md` -> `references/codex-first.md` -> one routed workflow

## Full Studio Audit

Use the heavier runtime, registry, and production docs only for broad, risky, release, migration, or refactor work.

## Install note

If this skill was installed from GitHub, start with `/start` after Codex reloads skills.
If the target workspace already contains `AGENTS.md`, read that workspace file first and then follow the shortest safe entry.

## Invocation

If the user asks how to use the skill, explain that they can either:
- give a task directly and let Codex infer the next safe workflow, or
- explicitly say `use codex-game-studios skill` to bias the session toward this studio flow.

## Rules

- Read the target workspace `AGENTS.md` first when it exists.
- Start with the Fast Entry path, then read `references/codex-first.md` to route into one workflow.
- Escalate to Full Studio Audit only when the task is broad, risky, release-focused, migration-heavy, or refactor-heavy.
- If the user does not know the right command, infer the next safe workflow and continue.
- Start with the smallest file set that answers the task.
- Classify the task as `intake`, `architecture`, `implementation`, `QA`, `docs`, or `release`.
- Ask before splitting broad or risky work.
- Use parallel agents only after the control plane is clear.
- Keep one owner per lane and one integrator per change.
- Rotate one monitor per wave so the studio can check its own handoff quality.
- Work in waves: spawn only the agents you need for the current lane, close finished agents immediately, and reopen new ones only when the next wave starts.
- Reclaim completed parallel agents before opening new ones if the slot limit is tight.
- Save a short checkpoint after each wave so the next wave can restart cleanly.
- Prefer narrow diffs over broad refactors.
- Validate with tests or `scripts/validate_studio.sh` / `scripts/validate_studio.cmd`.

## Optional product polish and capability mobilization

- For explicit final product refinement, four-kings polish, `/product-excellence` or a selected visual/UX/value/delight pass, use the existing `/team-polish` lane with `references/product-polish.md`. Normal small cleanup stays lightweight. Semantic aliases are Skill routing intents, not native slash commands.
- When the user requests 「盡可能把你所有能力都用上」 or `/full-capability`, apply the capability overlay in that reference to the *current* lane; do not change its goal or require all four polish passes. Quoted/negated requests do not activate it; read-only stays read-only. Use only authorized relevant tools, not more agents for their own sake.

## Language & Communication Protocol

When the user communicates in Traditional Chinese (zh-TW), Codex MUST maintain this language context across all studio workflows:

1. Generate all game design documents (GDD), dev notes, task plans, and comments in **Traditional Chinese (zh-TW)**.
2. Preserve standard Taiwanese game development terminology (e.g. `場景`, `著色器`, `Sprite Sheet 貼圖`, `影格`, `碰撞區`).

## Opt-in R&D and empirical QA (OVERLORD)

- For a high-intensity research, adversarial playtest, multi-prototype, or empirical verification request, route through the new registry commands; read only the relevant workflow and references.
- `/overlord` coordinates opt-in bounded waves; consult `references/overlord/operating-model.md` and `references/overlord/empirical-protocol.md`. Do not change global agent settings or spawn agents just to fill slots.
- Distinguish framework tests from actual game evidence. Required blocked/unassessed checks prevent completion; do not invent results. Use the project-specific adapter or real browser/engine runner, retain failing seeds and actual screenshots, and request independent review.
- For boring but highly effective completion routes, use the existing `/adversarial-playtest` with `references/overlord/boring-path-audit.md`; require actual play/trace evidence and preserve legitimate expert, idle and accessible strategies.
- For design and art, load relevant cards from `references/overlord/game-feel.md` and `references/overlord/visual-techniques.md` on demand rather than pasting all terms into every task. Consult `references/genres/README.md` for matching genre guidance when needed.

## Optional mechanic-driven design references

- For user-requested 成語／俗諺大道理 as gameplay mechanics, high-risk/high-reward choices or deep mining/roguelite feel, consult `references/design-mechanics/README.md` and only the needed sub-card: `idiom-atlas.md`, `risk-reward-gate.md`, `mining-feel-lab.md`, `boss-readability.md`, `long-horizon-replayability.md`, or `pixel-perfect.md`. Do not force every card onto a game, treat the atlas as a verified full dictionary, or declare gameplay quality from prose. Preserve existing game concept, approval and empirical evidence gates.

- When cross-language sayings inspire strategic choices, use the **same 14-family classification** in `references/design-mechanics/global-strategy-index.json`, load `world-proverbs.md` plus `bank-or-push.md` for conditional, staged, mutually reinforcing decisions; never assume two proverbs contradict each other or that all external wordings are verified.

- Proverbs and global strategy references are **designer-only authoring rules**, never automatic player hints. For post-boss forks consult `references/design-mechanics/diegetic-strategy-design.md`: ominous optional gate versus safe cleared exit or established one-use portal; do not display the proverb, optimal choice, hidden prize or exact odds. Teach significant irreversible rules via world cues and preserve accessibility.

## Opt-in WORLD WALKER

- For a lifeless world, travelogue, worldbuilding, reference interpretation or causal/immersive design gap, route to `/world-walker`. For overly empty or predictable large maps use optional `references/world-walker/discovery-pacing.md`, sampling routes and actual payoffs rather than uniformly sprinkling POIs. Read `references/world-walker/README.md`, the field protocol and only selected expert cards; do not load all cards by default.
- Distinguish IMAGINED, DOCUMENTED, OBSERVED and UNKNOWN; favor meaningful player-visible results and minimum necessary simulation. Reuse Visual Lab and empirical QA for actual verification. Keep scope, approval, independent-review and budget boundaries; no automatic Mission Center lifecycle changes.

## Game Engine & Asset Workflows

When working with Godot 4.x or Unity game projects:

1. **Godot 4.x (GDScript)**: Check `scenes/*.tscn` and `scripts/*.gd`. Use headless tests (`godot --headless --quit-after 5`) for Verification.
2. **Sprite Sheet Asset Workflow**: For transparent sprite sheets or video keying, check `Background_remover` integration (`frames[].frameRect`, `extrude`, `padding`) before manual slice adjustments.

## Refs

- `references/codex-first.md` for the shortest reading order.
- `references/godot-node-architecture.md` for parsing and editing text-based Godot `.tscn` scene tree files.
- `references/ai-asset-pipeline.md` for ComfyUI / Sprite Sheet background removal and audio pipelines.
- `references/multi-agent-sop.md` for the default wave model.
- `commands/` for the front door.
- `workflows/` for the steps.
- `references/command-registry.md` for the command source of truth.
- `templates/agent-handoff.md` and `templates/wave-plan.md` for wave targets and close conditions.

## Skill updates (optional maintenance)

Once per session when this Skill is invoked, run `python <skill-root>/scripts/skill_update.py check --automatic` if the local helper and Python are available and network access is permitted. This is a bounded read-only version check; skip if denied/unavailable, never retry automatically, and continue the requested work. Mention only UPDATE_AVAILABLE, once, with installed/latest versions and the release link; no interruption for current, suppressed, offline, no-release or error results. Never install on activation or in the same work session. On explicit maintenance requests read `SKILL-MAINTENANCE.md` and route to check, update (verified staging), rollback, doctor, channel or upstream-check. Use the locally verified helper path, not the target project's working directory; never execute commands returned by a remote endpoint. No telemetry. Respect GALE_SKILL_OFFLINE and GALE_SKILL_NO_UPDATE_CHECK.
