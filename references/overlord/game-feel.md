# Game feel and systemic design cards — 28 techniques

Inspired by the user-supplied rage-prompt vocabulary. Select only relevant techniques; specify measurable player outcome and constraints. Never apply all cards by default. Bot metrics identify issues, not fun or fairness alone; validate with humans. Avoid manipulative reward systems and hidden spending pressure.

| Technique | Use / trade-off | Evidence |
| --- | --- | --- |
| Favor the shooter | Multiplayer lag compensation; bounded rewind and fairness to both parties. | Compare hit outcomes across latency/jitter and cover crossing. |
| Bullet magnetism | Optional aim assistance for target platform; avoid unfair competitive advantage. | Measure hit rates and unintended targeting with assist on/off. |
| Hit confirmation | Distinct hit/kill visual and audio feedback. | Confirm feedback only on actual hit; latency and accessibility. |
| Sound occlusion | Directional/attenuated sound behind obstacles. | Test matched source positions, distance and occlusion. |
| Audio prioritization | Budget critical cues above low-priority effects. | Stress many simultaneous sources; critical cues remain audible. |
| Silhouette readability | Distinct shape of threats, tools and allies. | Grayscale and distance screenshots; user identification. |
| Air strafing | Airborne steering where genre needs it. | Trajectory/input sweeps and corner exploit checks. |
| Momentum preservation | Retain intended movement through transitions. | Velocity continuity across jumps/slides; no unlimited acceleration. |
| Coyote time | Short post-edge jump grace. | Boundary test just before, at and after grace interval. |
| Input buffering | Queue near-valid input briefly. | Test earliest/latest windows; no unintended double triggers. |
| 40-second rule | Exploration pacing heuristic; tune by genre, not rigid universal law. | Map time between meaningful choices, quiet intentional intervals. |
| Visual weenies | Recognizable navigation landmarks. | Check multiple routes/views and player orientation. |
| Sightlines | Visible routes, cover and threat readability. | Inspect viewpoints, blind spots and fair reaction time. |
| Weight transfer | Vehicle/character mass response in acceleration and braking. | Fixed input trajectory, stability and visual motion. |
| Drift forgiveness | Assist recoverable slides in arcade driving. | Measure entry/exit success across skill levels; avoid sim distortion. |
| Active ragdolls | Physics bodies with active pose control. | Collision and recovery stability under representative forces. |
| Systemic interactions | Mechanics combine into emergent decisions. | Interaction matrix, unexpected combos, invariants and emergent play. |
| Diegetic UI | Information embedded in world objects where readable. | Findability, readability and accessible fallback. |
| Audio ducking | Temporarily lower less important audio. | Mix tests, voice/cue intelligibility and recovery. |
| Loot gradient | Reward value varies with risk and area. | Compare value/risk/time across routes; prevent dominant safe farming. |
| Variable ratio rewards | Variable action-count rewards only when appropriate and transparent. | Check distribution and player autonomy; no manipulative monetization. |
| Pity timer | Explicit bound on repeated bad luck. | Test maximum streak and reset/accumulation rules. |
| Economy sink | Resources removed through meaningful spending. | Conservation with named sources/sinks, inflation and progression. |
| Encumbrance | Weight/capacity trades mobility against rewards. | Boundary values and inventory consistency. |
| Rubber banding | Bounded catch-up where intended. | Gap distribution, fairness and no exploit via intentionally losing. |
| One-shot protection | Prevent unwanted instantaneous loss in specified conditions. | Damage boundary, cooldown and multi-hit rules. |
| AI director | Adaptive pacing based on observable player state. | Difficulty caps, reproducible events, recovery windows and fairness. |
| Invisible tutorial | Teach through environment and feedback. | Human first-play observation; explicit accessible help remains available. |

## Additional cross-disciplinary checks

- Human factors: input remapping, reduced motion, subtitles, color-independent signals, cognitive load, accessible alternatives, localization overflow.
- Simulation: deterministic clock and seeded RNG, authoritative state, save/load, finite numbers, resource conservation, legal transitions, progress conditions.
- Economy: reward/sink balance, opportunity cost, player agency, no degenerate dominant loop; disclose assumptions.
- Audio: distinct hierarchy for feedback, danger and ambience; test under load and muted conditions.
- Analytics: define event schema and consent; use aggregate local telemetry without personal data; do not overfit engagement metrics.
