# WORLD WALKER field protocol

## 1. Contract and baseline

Identify the target game, game loop, current build/revision, canon, player perspective, allowed scope, supported platform, target frame time and time/compute/storage limits. For a concept-only project explicitly label prototype not available. Default to discovery/read-only of the target game; implement only if within user-approved scope and existing approval gates. Do not alter saved games, live services, user files or world canon to make an imagined story true. No automatic task promotion.

## 2. First-person expedition

Temporarily stop thinking like the developer. Imagine a lived world consistent with the supplied rules. Ask: what do I see, hear, do, encounter, avoid, need and surprise myself with? How do other entities respond? What happens before, during and after an event? What if I never act? Compare different situated roles, not just the hero. Record normal, unusual and extreme cases proportionate to the task. If pause/turn-taking/abstract mechanics intentionally stop time, respect that and test the intended idle contract instead of adding autonomous simulation.

Explore past traces, current daily life, immediate event, aftermath and longer-term evolution where useful. Offscreen continuity and time jumps are hypotheses; do not require simulation of every citizen or century. Treat invented events as hypotheses, never as verified field notes.

## 3. Return to engineering

Compare imagined scenes to actual source, assets, runtime and player-facing evidence. Record:
- IMAGINED: proposed/fictional scenario; never cite as actual behavior.
- DOCUMENTED: project spec or code inspection only; cite path/revision and distinguish intent from execution.
- OBSERVED: actual run or inspected output; attach build identity, seed/steps/settings, artifact and result. Screenshots alone do not verify interaction or causal logic.
- UNKNOWN: missing or contradictory evidence; specify next check. For test outcomes use the existing PASS / FAIL / BLOCKED / NOT ASSESSED contract; do not relabel unknowns as passes.

For explorable large levels, optionally use [Discovery Pacing Audit](discovery-pacing.md): sample routes, traversal speeds, actual clues and payoffs, intentional quiet, unreachable promises and repeat visits. Do not confuse 2D map area or item counts with player experience; no fixed encounter-per-distance/time mandate.

Draw a small cause -> state -> observable cue -> player consequence chain. Check reverse causation (what else could explain it?), no-input/leave-return continuity if relevant, trace/aftermath, remove-one-feature (ablation), and unprimed review. The blind critic sees the target, acceptance criteria and actual outputs, not the creator's explanation. A second persona of the same model/session is not independent.

## 4. Collision and prioritization

Compare status quo, strongest feasible change and a materially different alternative (including one unconventional option when relevant). A skeptic challenges the player value, observability, accessibility, canon consistency, cost and hidden failure modes. Reject high-cost invisible detail and unjustified simulation; preserve deliberate stylization, pacing and fun. Compare representation tiers: static environmental clue -> scripted event -> shared state/low-frequency aggregate -> full simulation only when warranted. Prefer reusing assets and systems. Do not force a feature per observation or equal-weight rankings. Use qualitative impact, confidence, development effort, runtime/memory/storage cost and regression risk; mark unknown estimates. Fix mandatory regressions separately. Select a small slice with acceptance criteria, budget, baseline and stop rule; keep deferred/rejected ideas and reasons. No claim of fun, novelty, numerical savings or optimality without evidence.

## 5. Execute and verify through existing lanes

When approved, route the selected work to existing studio lanes: visual-lab for rendering; prototype-arena for comparison; dev-story for implementation; empirical-verify for actual launch; invariant-check, replay-seed and adversarial-playtest for systemic counterexamples; perf-profile for actual performance. Run required checks on the specific build; retain actual captures/traces and failures. No fake results, no changes to tests or quality targets just to pass. Reuse project-specific adapters and the OVERLORD empirical protocol; no new test framework or live load. Use a representative target device for performance claims, not headless FPS. Assess gameplay with humans when needed; AI viewpoints only generate hypotheses. If required evidence is missing, mark blocked/not assessed, retain next step. Stop when the agreed gate passes, budget expires or a blocker needs approval; checkpoint rather than loop indefinitely. If Mission Center exists, hand back findings for its existing authorized lifecycle; do not duplicate task truth.

## 6. Handoff

One concise field report with selected roles and reasons, observed baseline, imagined scenarios, evidence-tagged gaps, alternatives, chosen/rejected items, acceptance conditions, raw evidence, risks, files and recommended_next_step. Keep only useful details; no compulsory travel novel for a tiny task.
