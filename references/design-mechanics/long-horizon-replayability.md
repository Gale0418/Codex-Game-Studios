# Long-Horizon Replayability | 不只做出漂亮的第一個十分鐘

Opt-in audit for games that **promise long-term variety, roguelite builds, exploration or durable systems**. Not every narrative/puzzle game should be infinitely replayable; a deliberately short authored campaign may be complete. Genre defaults and procgen are hypotheses, not proof of depth.

## Distinguish three concepts

- **Content quantity**: number of maps, layers, items or bosses. Counts don't prove variety.
- **Decision depth / combinatorial synergy**: different tools, environments, abilities and enemy patterns yield different meaningful tactics; truly useful choices rather than recolors or a single dominant path.
- **Experiential surprise / discovery**: optional new information, system interactions, events or emotional rewards across the *actual* played routes; not just new RNG combinations. Where installed, use optional WORLD WALKER discovery pacing, but never require that separate branch.

## Test plan

1. Freeze current core loop, intended session length, release stage, completion target, user segment, all run modifiers and actual build. Set genre-relevant horizons: first-time onboarding, repeated session(s), middle-game, and late-game **only within available budget and actual content**; the 'fifth hour' from a review is a hypothesis, not a certified industry target.
2. Enumerate mechanics and **synergy matrix**: tools × environments × hazards × upgrades × player actions. Classify each as meaningful strategic variation, cosmetic difference, dead option, accidental exploit, or unknown. Don't claim exponential complexity from theoretical product counts.
3. For seeded/procedural content, test constraints: reachability and return path, required tool placement, safe start, content collisions, repeated layout motifs, hidden-room payoff, rare event fairness, item duplication and no softlocks. Different seeds must be truly different yet satisfy contracts.
4. Use bounded bot policies (greedy, cautious, curious, stubborn/minimal-input, speedrunner and advanced synergist). Measure build diversity and choice entropy only as proxies; **Shannon entropy is not fun**. Compare player-reported tactics, meaningful decisions per session, repeats, discovery payoffs and strategic counters. Don't invent sample size or represent bots as independent human players.
5. Integrate Boring Path Red Team: if one safe tool/policy always dominates, investigate; if the core game is intentionally an optimization sandbox, don't penalize expertise. Test intentionally safe paths alongside risky paths with fair reward gates.
6. Play actual releases with representative humans when possible, compare first-run, repeat-run and late-stage (if supported). Report completed horizons, total actual hours, device/seed/state, aborts, novelty judgments, and access or budget limits. If long-term actual play not performed, result `NOT ASSESSED`, not a '5-hour replayability PASS'.
7. Favor a small number of **systemically interacting** mechanics and authored surprises over a large number of shallow random variants. If a once-only mystery intentionally has a single answer, do not falsely score it as failed replayability.

Use existing `/prototype-arena`, `/adversarial-playtest`, `/invariant-check`, `/replay-seed`, `/team-level` and `/empirical-verify`. No mass spawning new agents, background play or paid player recruitment without authorization.
