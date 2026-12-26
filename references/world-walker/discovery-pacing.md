# DISCOVERY PACING AUDIT | 探索發現節奏稽核

Optional world-design lens under [WORLD WALKER](README.md) and the existing [Team Level](../../workflows/team-level.md). Purpose: a large open world should provide **player-led curiosity, legible opportunities, meaningful discoveries and deliberate quiet**, not an evenly spaced field of identical POIs. No new Skill, native slash command, runtime engine, spawn requirement, world generation system, mission tracker or mandatory reward timer.

## What to call it

- Point of Interest (POI) Density: frequency and distribution of **perceivable** interesting places; quantity alone cannot certify quality.
- Discovery Pacing / Exploration Pacing: timing, contrast and sequence of clues, reveals, choices and consequences along traversal.
- Curiosity-Driven Exploration: player freely chooses to follow a question, sightline, sound, environmental clue or unexpected event. An authored mystery is optional, not always a loot chest.
- Landmark / Sightline / Signposting; Occlusion and Reveal; Environmental Storytelling; Knowledge Reward; Prospect / Vista; Pacing Contrast and Negative Space.
- Internal audit terms (not universal industry metrics): time-to-next-intrigue, time-to-meaningful-payoff, clue-to-payoff continuity, repeated-content ratio, route/entry coverage and false-promise rate.
- **Not equal spacing**: no universal forty-second rule, metres-per-secret quota or fixed number of POIs per square kilometre. A 40-second observation in a level-design article is a context-specific heuristic, not a FromSoftware/Nintendo production specification or an acceptance threshold.

## Intent and evidence boundary

Start from the user's actual game loop and approved scope, player agency, canon, audience, supported camera, walking/running/ship/flying speeds, route graph, loading/fast travel and intended map scope. Confirm whether the target is an explorable **gameplay map** or only a cinematic vista / concept city / background. In the latter, audit scene readability and promises, not imaginary walkable content. Before any work, distinguish IMAGINED design from DOCUMENTED source and OBSERVED build/play; if no runnable level/adapter, exploration quality is NOT ASSESSED.

## Multi-scale weaving

1. **Macro (world/region):** a distant, distinctive landmark suggests possible destination; large terrain, skyline and visual contrast make bearings legible. Offer more than one plausible route, with unique biome/district histories and optional unknowns. Some horizons are atmosphere only, but do not repeatedly imply an explorable place that isn't reachable without clear framing.
2. **Meso (district/route):** place a curious signal near a meaningful fork: unusual silhouette, sound, activity, terrain break, partial story, weird infrastructure. Use occlusion, elevation, alternate approaches, shortcuts and vertical layers to create anticipation. A purposeful empty traverse can build awe, isolation, danger or relief.
3. **Micro (moment-to-moment):** discover details such as footprints, responsive fauna, architectural traces, environmental changes, a small interactive surprise or new vantage. A payoff may be a new fact, emotional beat, affordance, choice or view—not necessarily loot, quest text or enemy combat.
4. **Clue chain:** TEASE -> PLAYER CHOICE -> FOLLOW-THROUGH -> PAYOFF -> AFTERMATH / NEXT QUESTION. Every clue need not pay immediately or at the exact target; record intentional red herrings and delayed payoffs, but don't string together empty rooms that imply rewards that never arrive.
5. **Variation:** interleave major authored moments, mid-scale changes, tiny environmental cues and intentional quiet. Avoid repeated identical caves, NPC errands, loot containers or one beacon every X seconds. A player should sometimes choose a detour and sometimes enjoy a view without being assigned chores.
6. **Access and mobility:** test multiple entrances, roads and shortcuts at representative speeds, camera heights, vehicle/flight altitudes and daylight/fog conditions. High-speed racing, spacecraft traversal and quiet life sims have very different timescales, signal ranges and turn costs. No mandatory secret on every road.
7. **Bounded content reuse:** prioritize unique revelations and recombination of existing assets, systems and world states. Do not require full NPC simulation, hundreds of handmade dungeons or additional assets to fill a heatmap. Reuse WORLD WALKER world-causality lenses and existing art / level workflows when appropriate.

## Route-time evaluation

Use a small representative **route sample** rather than uniform Euclidean spacing or a simple POI count:

- Baseline: build, tested gameplay mode, route start/end, player persona, novelty to player (first visit versus repeat), expected travel speed/input, day/weather, fixed seed and recording method.
- Choose candidate routes: obvious main road, off-path curiosity detour, fast-travel/vehicle shortcut, alternate entrance, wrong turn/dead end, accessible or low-attention route. For a compact level select fewer. A destination can have multiple approaches.
- For each *actual* run, timestamp **first noticeable cue**, player decision/turn, meaningful reveal, payoff, dead end, downtime and next clue. Ask blind/unprimed players what they **expected**; use a simulator only for testable movement/rules, not feelings. Missing hardware or video -> NOT ASSESSED, no fabricated timings.
- Report distribution/range by route rather than a misleading global mean. Compare long unmotivated gaps, repetition, unearned fake promises, route choice, missed meaningful content and optional paths that feel involuntary. 'Discovery' is context-specific: don't count every patch of grass or identical chest as meaningful.
- Compare **A** keep quiet, **B** improve signage/landmark/clue and reuse one existing event, **C** a small authored unique experience. Choose on visible player value, new knowledge/choice, production + runtime cost and lore; a high-cost new boss is not the default.
- Test negative space deliberately: if a barren crossing serves dread, grandeur, preparation or navigation, preserve it when relevant players can perceive that purpose. Otherwise shorten travel, diversify cues or revise the promise. A counterexample to 'always fill gaps' is required.
- Reject 'mandatory treasure everywhere' and 'mark every icon on the map' unless that's the actual game fantasy. Don't penalize curiosity, hidden secrets or player-chosen exploration. Consider optional accessibility aids, navigation clarity and motion comfort.
- When approved, hand off map changes through existing [Team Level](../../workflows/team-level.md), [Visual Lab](../../workflows/visual-lab.md) or [Prototype Arena](../../workflows/prototype-arena.md) as appropriate, and test real play with [Empirical Verify](../../workflows/empirical-verify.md). Existing [Adversarial Playtest](../../workflows/adversarial-playtest.md) can check the fastest route that skips all discovery. No automatic task creation, publication, live-service changes or separate testing framework.

## Output format

Route/entry | Speed/view/time-state | Curiosity cue | Anticipated destination/choice | Actual tested discovery/payoff | Intentional quiet | Gap or false promise | Confidence/evidence | Proposed smallest change/alternative | Validation result.

Keep raw paths/input traces, screenshots/video when authorized; note missed routes, player differences, intended dramatic quiet and counterexamples. Do not assert discovery rate/fun, performance uplift or even complete coverage without measured evidence. Stop on accepted questions, constraints, resource cap or absent playable evidence, and return a checkpoint.

## Sources (reviewed 2026-12-24)

- Hidetaka Miyazaki, [PlayStation Blog interview (2022-01-28)](https://blog.playstation.com/2022/01/28/an-interview-with-fromsoftwares-hidetaka-miyazki): balancing freedom, open-world exploration and pacing; not an equal-density specification.
- [TU Delft / Gómez-Maureira et al., empirical curiosity-driven level design](https://research.tudelft.nl/en/publications/level-design-patterns-that-invoke-curiosity-driven-exploration-an/) (2020): 254-participant study on exploration patterns; not a single ideal interval.
- [GDC 2021, Kelsey Beachum, Outer Wilds](https://gdcvault.com/play/1027008/Independent-Games-Summit-Sparking-Curiosity): diegetic clues and nonlinear curiosity instead of mandated quests.
- [GDC 2019, Subnautica design](https://www.gdcvault.com/play/1025745/The-Design-of-Subnauticann): radio signals, mystery, fear and exploratory structure.
- [MY.GAMES lead level designer, POI Diversity Rule](https://medium.com/my-games-company/how-to-make-an-exciting-open-world-the-pois-diversity-rule-90de6d748eac) (2023): event cadence and diversity; the cited ~40s Breath of the Wild estimate is practitioner observation, not a universal rule.
- [Nintendo CEDEC triangle-rule translation summarized by Game Developer](https://www.gamedeveloper.com/design/enjoy-a-bit-of-fresh-insight-into-how-nintendo-built-i-breath-of-the-wild-i-) (2017): terrain occlusion provides both route choice and curiosity.
- [Level Design Book — Pacing](https://book.leveldesignbook.com/process/preproduction/pacing): nonlinear path and changing density.
- Community counterexamples: [Reddit: Erdtree DLC empty spaces](https://www.reddit.com/r/Eldenring/comments/1pryyyi) (2025), [Reddit: empty space serves dread](https://www.reddit.com/r/Eldenring/comments/1mudj1w) (2025). Both are subjective player experiences, not representative statistical evidence.

Professional terms are grounded where cited; the protocol and internal audit measures are original synthesis, not a copied prompt pack.
