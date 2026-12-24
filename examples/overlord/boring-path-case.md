# Synthetic boring-path audit exercise — not a real game test

**Project:** fictional ocean-beach cleanup demo. **Environment/seed:** not provided. All policies, rewards and bugs below are **IMAGINED hypotheses**; no gameplay has been run.

| Policy | Hypothesis | Discriminating local test | Evidence status |
| --- | --- | --- | --- |
| Intended cleanup | Move across several beach zones and remove trash | Play the approved tutorial and a full cleanup route | NOT ASSESSED |
| AFK passive | Player gains rewards while doing nothing | Isolated disposable save, fixed game clock, no actions | NOT ASSESSED |
| Greedy spawn camper | One near-base trash pile respawns quickly and out-earns exploring | Match equal wall/game time, seeds, initial equipment and progress | NOT ASSESSED |
| One-button spam | Auto-collect near one location completes the mission | Replay a fixed input trace and check objective vs rewards | NOT ASSESSED |
| Efficient explorer | Fast, varied route earns similar rewards with more decisions | Compare route coverage, unique actions and risks | NOT ASSESSED |

Classification is **unknown** until tested. A static spawn node may be an intended accessibility path. A repeatable state duplication would be an exploit and needs a separate failing-before/passing-after invariant test. Fixes could be: make explored cleanup visible, offer reasonable reward variety, constrain accidental duplication, or leave a deliberately relaxed idle option intact. Do not artificially slow progress or claim success without measured and human-play evidence.

Acceptance proposal: intended routes remain viable, objective and currency conservation hold, no new inescapable softlocks, and the boring policy no longer *unintentionally* dominates across agreed cases. Measure performance on target hardware; obtain independent human feedback on fun. Decide explicit thresholds **before** tuning; no invented benchmark values.
