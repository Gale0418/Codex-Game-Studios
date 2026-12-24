# BANK OR PUSH — 風險時機與保本決策

This complements [Risk–Reward Gate](risk-reward-gate.md), [Global Proverb Mechanics](world-proverbs.md) and [the unified taxonomy](global-strategy-index.json). It is a design lens, **not** a real-money gambling mechanic, paid wagering service or required minigame.

## Core correction: complementary, not contradictory

「富貴險中求」與「見好就收／手中之鳥」不必互相矛盾：

1. **Before a trip / 探索前**: commitment and preparation. The risky route might be the only route to a valuable *optional* discovery.
2. **After earning something / 已有收益**: newly obtained value introduces a new cost of failure. A choice that was sensible five minutes ago might no longer be sensible.
3. **Bank-or-push checkpoint / 抉擇點**: continue, safely extract, or use a different **skill-based** route. The best choice depends on state, mastery, knowledge, failure cost and player goals.
4. **After success/failure / 結果與後續**: outcomes are legible; a loss can carry learning if appropriate, but not obligatory reward farming. Later state can change a new expedition's best choice.

The same proverb can become attractive or inappropriate at different states. Store **condition and stage** with each relationship; never hard-code a permanent "proverb X defeats proverb Y" hierarchy. A player may take the daring route and later cash out successfully — both principles were used intelligently.

## User-supplied TV-show example (FICTIONAL POINTS, not actual wagering)

A hypothetical contestant has **100,000 points guaranteed if they stop now**. They can attempt another challenge: **1,000,000 points if successful, zero if they fail**. The 100,000 is genuinely lost on a failed push in this scenario; otherwise the maths differs.

- Bank now: certain 100,000.
- Push: expected payout `p(success) × 1,000,000 + (1-p) × 0`.
- **Risk-neutral monetary break-even** (ignoring time and effort): `p > 0.10`; equality at 10%. This calculation is **not** the optimal decision for every person and not a measured success probability.
- A cautious player may value certainty more; an expert may raise success probability through skill; an explorer may value the new route or story more than score. If the stakes are already permanently banked, failure cannot delete them.
- Show the prize, what can be lost, the option to stop and (where the design promises transparency) meaningful hazard information **before** pushing. Do not invent a percentage for a hidden RNG/system. On real build, test whether the displayed and actual outcomes match.

## Risk, option value and player agency

- **Payoff diversity**: currency, knowledge, shortcut, rare equipment, reputation, recovered ally or one-time scene. Hard paths should be *worthwhile relative to player goals*, not automatically more coins per minute.
- **Loss and fallback**: points/cargo can become zero when that is the informed stake. A failed exploration may still leave learned boss patterns, clearer terrain or a recoverable cache *if intentionally supported*; do not turn guaranteed consolation into the safest farm.
- **Opportunity cost**: compare spent time, equipment wear, rescue distance, future progression and forfeited alternatives, not just immediate prizes.
- **Timing windows**: allow a reliable checkpoint after some gain; sometimes a player who repeatedly pushes risks eventual ruin. Check whether the bank button is ever realistically chosen.
- **Three routes**: safe bank; daring continuation; alternate skill/knowledge-based route (when fitting). The third is an actual meaningful option, not an illusion.
- **Player skill and difficulty**: winning odds can depend on real mastery, equipment, accessible controls and visible hazards. Avoid arbitrary fake risk odds or hidden rule changes.
- **Anti-dominance**: do not make never-risking permanently superior by farming one safe node, or every-risk permanently superior by always increasing payouts faster than losses. Legitimate mastered speedruns, idle and safe/casual routes remain allowed.
- **Not an actual casino**: no paid betting, deceptive monetization, retention manipulation, fake near misses or forced real-money risk. This design is about fictional decisions and game outcomes.

## Example: vertical archaeology (IMAGINED; NOT ASSESSED)

A digger at a safe elevator has already collected intact artifacts (the **bankable** reward). A newly detected high-pressure vault contains an **unbanked ancient machine ability**; reaching it risks wrecking the drilling rig and forfeiting the current cargo. The player may withdraw now, attempt the vault, or first spend energy studying pressure cycles. The vault's warning, choice and recovery conditions are visible. The dramatic hook is not a larger pile of generic ore but an *entirely new way to explore*.

## Acceptance and empirical check

Record the exact game build, initial state, claimed probability/source if any, player role, risk preview, safe/push/alternate outcomes and actual traces. Compare representative novice/expert policies and held-out seeds with existing [Prototype Arena](../../workflows/prototype-arena.md), [Balance Check](../../workflows/balance-check.md), [Boring Path Red Team](../overlord/boring-path-audit.md), [Empirical Verify](../../workflows/empirical-verify.md). Check exit/withdrawal, duplicate rewards, no-input exploits, accessibility, recoverability and localization. Revisit results at different states (zero cargo, moderate cargo, rare discovery). Report PASS / FAIL / BLOCKED / NOT ASSESSED; not a proof of fun or rationality. Use human play before claiming the tension works.

## Source discipline

- [BoardGameGeek — Push Your Luck](https://boardgamegeek.com/boardgamemechanic/2661/press-your-luck): describes settling for current gains versus risking for more, including game-show examples.
- [Treccani — risicare](https://www.treccani.it/vocabolario/risicare/): "chi non risica, non rosica".
- [Centro Virtual Cervantes — más vale pájaro en mano...](https://cvc.cervantes.es/lengua/refranero/Ficha.aspx?Lng=0&Par=59052): certainty, protecting current gains over risky hope.
- [Existing Risk–Reward Gate](risk-reward-gate.md) and [World Proverb Atlas](world-proverbs.md) for game-design hypotheses.

These are original mechanics interpretations, not verbatim rules from a television show or endorsements. No actual gameplay has been run for this synthetic example.
