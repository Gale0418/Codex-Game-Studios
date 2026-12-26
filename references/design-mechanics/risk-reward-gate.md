# Risk–Reward Gate | 富貴險中求，不等於白白送死

An optional **designer-only** gameplay design and empirical audit, not a universal rule or guarantee of payout. **The proverb and the complete strategy must remain hidden from the player**: no overt moral, named strategy button, or hint telling them whether to risk or retreat. Follow [Diegetic Strategy Cues](diegetic-strategy-design.md) to teach through a dangerous-looking door, safe return corridor / one-use portal, and actual consequences. Designed to turn player-controlled danger into understandable, tempting and worthwhile decisions. Consult the [Chinese Idiom Atlas](idiom-atlas.md) and [World Proverb Atlas](world-proverbs.md) through the [shared strategy index](global-strategy-index.json); do not implement every saying. **Risk and retreat are not opposites**: the same expedition can justify courage when entering and prudence after accumulating cargo. Use [Bank-or-Push](bank-or-push.md) for state-dependent decisions, not a hard-coded good/bad proverb ranking. Use existing [balance-check](../../workflows/balance-check.md), [prototype-arena](../../workflows/prototype-arena.md), [adversarial-playtest](../../workflows/adversarial-playtest.md), [invariant-check](../../workflows/invariant-check.md) and [empirical-verify](../../workflows/empirical-verify.md); no new runtime engine.

## The seven-point risk contract

1. **Diegetic stakes / Clear telegraph**: the player can infer relative danger from in-world cues (rising pressure, ominous gate, fuel, hostile sounds, monster wind-up, collapsing supports) and see a reliable retreat route *before committing*. Do not write the proverb, announce exact hidden rewards or provide a numerical risk grade. Mystery is desirable; **major irreversible choice rules must still be learnable**, e.g. via an earlier one-use teleport that visibly expires, never an undisclosed loss of unique mainline progress. No fabricated probability or forced undisclosed loss.
2. **Meaningful opt-in**: a reasonable safer route must exist when genre/mission promises permit. A risky choice trades time, health, currency, cargo, equipment, opportunity or a save checkpoint for something distinct. A forced death isn't interesting risk/reward by itself. Explicit all-in routes can exist when narratively justified and fair.
3. **Proportional, genre-appropriate reward**: harder routes should offer convincing value, but not every risky attempt must succeed. Possible rewards include rare tools, new traversal capacity, hidden lore, knowledge that changes future decisions, shortcuts, cosmetic recognition, rescue outcomes or extra resources. Reaching a hard area and receiving only generic ore should be flagged against *promised* reward, not assumed universally defective.
4. **Failure-with-learning**: where suitable, a failed expedition retains map notes, enemy telegraph understanding, catalogued materials or a recoverable cache, not necessarily free compensation or permanent XP. Protect stakes; no automatic fail-to-win exploit, no punitive several-hours unrecoverable setback unless intended and signaled. Clear recovery/retry path.
5. **Tradeoff versus exploit**: risky route can be high return per successful attempt, but if safe AFK farming dominates in expected progress per real minute with lower failure cost, investigate. Conversely, if high-risk route is mandatory to progress, test fairness/accessibility. Don't fake a single optimal reward ratio. Compare across novice/expert skill, device and difficulty.
6. **Agency over chance**: risk should be learnable and mitigable via scouting, tool loadout, timing, alternative exit, deliberate play. Pure RNG-only wins are not skilled challenge. If RNG is used, show controls, recovery or bounded unlucky streaks *where appropriate*; avoid gambling-oriented incentives, paid loot, manipulative FOMO or hidden spending.
7. **Player perception and fair feedback**: observe whether the player understands what was gained/lost and why. Use inspectable danger signals, sound plus visual equivalent, result/aftermath, readable hitbox and navigation. Blind novice human play is required for conclusions about fairness/joy; bots provide objective counterexamples but not emotional certification.

## Decision packet (documented assumptions first)

- Player fantasy / core loop, intended audience, whether high danger is optional, target play session, current build, deterministic seed, difficulty and relevant support/accessibility.
- Route A **safe**; B **risky**; C **alternative skill-based**. For each: previewed threat, active decision, human skill opportunity, cost to try, likelihood/range if actually measured, success payoff, failure consequence, escape/retry, novelty and ability to observe.
- **Designer-side risk budget** over an expedition: fuel, health, structural stability, tools, time and carried discovery; identify **physical return/extraction points**, not player-facing "cash out" prompts. Think `push-your-luck` and `bank-or-continue`, not unavoidable gambling. Model resource loss separately from player frustration.
- Research and numeric estimates must be explicit. **Illustrative** expected net return may be written as `P(success) × reward − P(failure) × loss − expected time/opportunity costs`, but unknown probabilities must remain unknown, player risk appetite varies, and this scalar does **not** measure fun or replace skills/choices.
- Compare reward-per-active-minute vs reward-per-wall-minute, skill accessibility, first-try vs mastered attempts, safe route viability, novel information, dominant AFK/spam tactics, content reuse and performance. Use predeclared acceptance criteria instead of arbitrary thresholds.

## Stage-aware complementarity

**This section is confidential authoring analysis, not an in-game tutorial or reward calculator.** Before the expedition, daring can be sensible. Once cargo is acquired, stopping may become sensible; after a new ability is learned, continuing may again be rational. At each *bank-or-push checkpoint* consider current secured/unsecured gains, user skill, warning signs, failure loss and a safe route. For a **fictional points** illustration: bank 100,000 points now or risk them for 1,000,000 on success and 0 on failure. A risk-neutral expected payout crosses the bank at a 10% success probability, **if** those are the exact only outcomes and time/effort are ignored. Unknown game probability is NOT to be invented; changing skill, utility and learning value changes the decision. See [decision framework](bank-or-push.md).

## Four specific contrasts

| Principle | Mechanic | Counterfactual / safeguard |
| --- | --- | --- |
| 富貴險中求（俗諺） | Optional pressure-heavy cavern reveals an extraordinary research machine | If only plain money drops, did the promised danger feel worth it? |
| 急流勇退 | Extract now and keep discoveries, or dig to another chamber | Is retreat a respected strategy rather than a fake choice? |
| 破釜沉舟 | Voluntarily spend the rescue reserve on a one-time deep-core strike | Was irreversibility communicated and is this different from a forced boss? |
| 塞翁失馬 | A collapsed path exposes a different discovery, with known costs | Does repeated deliberate failure become the dominant farm? |

## Anti-grind and approval checks

Anti-grind check: test whether safe one-button farming produces better meaningful progress than active risk, and protect intentional idle/accessibility routes. Approval gate: an irreversible save reset, major economy redesign, new paid feature, live-service edit or unexpected narrative scope change needs the existing explicit authorization. Risk tuning cannot quietly overrule the user-approved player fantasy.

## Test plan and stop

1. Freeze baseline + environment and authorized scope; list risk signals and outcomes. If only a concept exists, mark all play outcomes `NOT ASSESSED`.
2. Prototype the **smallest** measurable slice using approved changes; compare safe vs risky vs alternative on matched scenarios and held-out seeds. Instrument only within authorized local/testing environment; no new telemetry or live accounts.
3. Use simulated agent policies for failure/exploit, and human play for emotional value, clarity and optionality. Check no softlocks/duplication, normal progression preserved, skill mastery does not trivialize every route, accessibility preserved.
4. Capture real trace/screenshots and exact build; guard against phantom success. Keep `PASS/FAIL/BLOCKED/NOT ASSESSED` separate from IMAGINED/DOCUMENTED/OBSERVED. Do not lower acceptance standards or fake target-device FPS.
5. Stop on evidence-backed acceptance, cap, user stop, blocker or repeated no-progress; log approved changes, rejected alternatives and smallest next check.

## Non-goals

Never use proverbs to justify gratuitous deaths, forced gambling, punishment-only design, artificial paywalls or always-high rewards. Some cozy, educational and story games deliberately feature little danger; use **meaningful choice** instead of forcing risk. Like the existing Boring Path Red Team, this is an optional lens, not a mandatory extra round.
