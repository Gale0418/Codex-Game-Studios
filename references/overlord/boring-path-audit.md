# BORING PATH RED TEAM | 最無聊的勝利路線

An opt-in extension to the existing [Adversarial Playtest](../../workflows/adversarial-playtest.md) and the OVERLORD empirical protocol. Do **not** create a second agent fleet, test harness or quality gate. The user's question is: **「假設玩家只想最無聊、最省力、最安全地過關，他會怎麼做？那會不會比正常遊玩更有效？」** The goal is to preserve meaningful choice, challenge and intended enjoyment—not punish valid speedrunning, mastery, accessibility, player creativity, safe play or automation/idle games by default.

## Definitions and counter-hypotheses

- **Dominant strategy**: an approach that performs better across sufficiently diverse meaningful situations, not just one lucky run. Overpowered in one niche or a single seed is not proof of dominance.
- **Degenerate strategy / optimal but boring**: an efficient, low-risk or repetitive route that systematically bypasses meaningful decisions or the intended loop. It can be rule-legal yet harmful to variety. Distinguish a **balance issue**, a **rule exploit** (duplication, invalid state, softlock) and a **legitimate high-skill shortcut**.
- **First-order optimal strategy (FOOS)** / **path of least resistance**: simplest reliable tactic discovered under the rules; use as a *hypothesis*, not a universal technical definition or measured psychological fact.
- **Reward hacking / perverse incentive**: the scoring/progression system unintentionally rewards actions that undermine the advertised player fantasy.
- **Strategy diversity / policy collapse / best response**: useful observations, not measurements of fun or sufficient evidence of degenerate play.
- **Counterexample**: a scenario, map seed, skill level or constraint where the supposed dominant route is inferior; seek it before changing balance.
- **Strongest alternative**: the cheap/boring path is *intentional* (idle/incremental, sandbox creativity, optimization puzzle, accessibility option, casual low-stress mode). Verify the game's actual intended audience and difficulty promises first.

## Prepare the experiment

1. Fix one actual target game build, ruleset, objective/exit condition, intended core-loop baseline, rewards, cost/risk, world state, seed/time/input profiles, and explicitly authorized local environment. Separate model-imagined hypotheses from inspected code and **actual game runs**. Define budgets, no-live-service rule, stop criteria and independent reviewer. If no executable game/adapter exists, propose tests only; verdict NOT ASSESSED.
2. Use adversarial player policies selectively, not an obligatory army:
   - **AFK/passive** — do nothing, idle, let timers/resources accumulate; test only if idle progression is allowed.
   - **One-button spam** — repeat one safe input or small fixed macro until completion.
   - **Corner-camper / safest route** — avoid danger, hide, wait for hazards, kite, use inaccessible vantage.
   - **Greedy local optimizer** — pick highest immediate reward-per-cost action repeatedly; never explore.
   - **Hoard-and-overlevel** — farm one early activity until all future tension evaporates.
   - **Restart/save-load grinder** — reset, reload, replay easy segments when valid and isolated.
   - **Single-route shortest-path** — ignore intended traversal or diversity; find dominant geography.
   - **Automation and no-input** — leverage built-in automation, free actions or safe loops as actual rules allow.
   - **Progression arbitrage** — maximize rewards while skipping intended objective (economy sinks/sources, loops).
   - **Creative mastery** — compare a highly skilled, interesting strategy so innovation isn't misclassified as a defect.
   Choose policies relevant to genre/platform; do not introduce banned inputs, external macros against online services or exploit live users.
3. Compare at least intended competent play, plausible boring optimal play and a materially different low-cost/creative approach. Fix comparable starting state and matched seeds; record action traces, actual wall time and in-game time, survival, progression, rewards, inputs, decisions, retry counts, risk and tested scenarios. If possible report reward-per-active-minute and reward-per-wall-minute separately; extreme AFK rewards may be a clue. Use time-to-goal, action repetition and exploration/decision diversity **as diagnostic proxies**, not a single aggregate fun score. No invented data or false independence: repeated seeds aren't independent human playtests.
4. Ask adversarial questions: Can I finish by holding one button? Stand still until I win? Farm a single node instead of doing the mission? Use only the cheapest tool? Repeatedly reset without penalty? Wait safely until opponents fail? Skip 90% of the core loop yet get the same reward? Does an apparent strategy survive several maps/seeds/difficulties? Is the game still rewarding experimentation? Would a voluntary player choose the boring path because other options are measurably worse?
5. Sort findings: (A) confirmed exploit/invariant breach, (B) repeatable degenerate dominance undermining the intended experience, (C) deliberate accessible or optimization mechanic, (D) unverified hypothesis. Prioritize A, but B merits intervention only if confirmed with diverse cases and product intent. Avoid artificial grind, forced timers, random punishment or nerfing ingenuity merely to enforce one designer-approved route. Often improve alternatives, diversify risk/reward, or remove useless choices instead of punishing efficient play.
6. Select a bounded and reversible remedy. Keep baseline and counterexample. Test actual patch against held-out seeds, multiplayer fairness if relevant, beginner and expert paths, accessibility/no-input expectations, progression/integrity invariants and performance. Capture failure-before/pass-after trace and permanently regress confirmed defects under existing [Empirical Protocol](empirical-protocol.md). Have a human player assess monotony, agency and fun; bots cannot verify enjoyment.
7. Stop on acceptance, cap, lack of progress or blocked capabilities. Report actual run count, not the requested test target. Don't certify a game fun or declare no dominant strategy from finite bots. Do not add telemetry, change a live service or alter existing game economy without approval.

## Small examples (IMAGINED, not results)

- **Beach cleanup**: a player ignores the coastline and farms one respawning high-value trash object. Compare actual cleanup/progression to reward accumulation; maybe improve distribution or make cleanup impact visible. Don't outlaw player choice or invent verified exploits.
- **Hover-racing**: a player holds BOOST on the same safe line and wins without steering; compare against active cornering and intended risk/reward over actual courses.
- **Hell amusement park**: a player duplicates the easiest profitable ride and never uses other systems; check throughput, cost scaling, queues and interesting trade-offs; expansion by repetition may be genre-appropriate.

## Evidence packet

Attach to existing [OVERLORD ledger](../../templates/overlord-evidence.md): intended loop, gameplay version, policy and seed/input trace, start/end state and observed result, comparison matrix, classification and counterexample, preserved legitimate routes, approved remedy, before/after and held-out tests, human play status, remaining unknowns and stop. Every PASS must name the actual tested build; not performed -> NOT ASSESSED.

## Sources and discussion (reviewed 2026-12-24)

- Soren Johnson, [Water Finds a Crack](https://www.designer-notes.com/?p=369) (2011): explicit concern about players optimizing reward/risk and dominant choices; it is an argument with historical game examples, not a universal law.
- David Sirlin, [Playing to Win](https://www.sirlin.net/articles/playing-to-win) (2014): distinguish high-level counterplay and true strategic degeneration; do not blame players for playing to win.
- [GDC 2012: Sid Meier on interesting decisions](https://www.gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions): simplify decisions that don't work; balance choice count and cadence.
- [r/gamedev: Turn games boring](https://www.reddit.com/r/gamedev/comments/sgjuof/) (2022): discussion of repetitive/optimal approaches. Community opinions are hypotheses, not representative measurements.
- Existing studio sources: [OVERLORD operating model](operating-model.md), [Game Feel](game-feel.md), and [replay-seed](../../workflows/replay-seed.md).
