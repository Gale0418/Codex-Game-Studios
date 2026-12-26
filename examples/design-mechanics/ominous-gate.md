# Ominous door after victory — synthetic, NOT ASSESSED

**Designer only — never put idiom names, risk grade or a strategy decision tree into player-facing UI.** This example depicts *intended visual storytelling*, not a screenshot or behavior verified in any actual game.

A player just cleared a difficult encounter and carries desirable loot. The hall ahead forks. To one side, a quiet, familiar return corridor (no enemy respawn in the established level state) or a familiar flickering one-use extraction portal. Straight ahead, a heavy gate leaks unnatural crimson light; the stone is scratched, a deep vibration is felt, a rare ancient mechanism is partly visible in the crack. The door is optional. No "Risk 90% / Reward 1000" pop-up. No NPC says "富貴險中求"; no HUD labels "bank or push".

**Invisible authoring rules:**
- `hidden_principles`: 富貴險中求 + 見好就收 (same scene, condition-dependent).
- `retreat`: reaching camp/extraction secures the already earned cargo; if this is truly a one-shot expedition, the threatening gate expires **only when the established world rule says it does**.
- `challenge`: entering the gate risks the **unbanked** cargo under existing rules, and offers a **genuinely distinct optional reward** if successful, without pre-announcing exact contents.
- `warning_language`: world geometry, contrasting light, hazard traces, spatial sound plus visual equivalent; the player decides the meaning.
- `counterexample`: if the player hasn't learned that portal usage ends the opportunity, add prior low-stakes demonstration or environmental warning, or leave the gate accessible later. Do not retroactively mark a player foolish.

**Stateful game checks (proposed, not performed):**
- After ordinary combat, cleared enemies remain defeated on the safe return route if using that variant. No new ambush by default.
- Portal variant consumes one charge exactly once; save/load, scene transitions, reconnect or retry cannot duplicate it.
- Loot banking happens at the intended physical checkpoint, not merely by standing near the exit. A saved 0-point outcome and a nonzero banked outcome remain consistent.
- Challenge closure happens **after voluntary extraction**, not merely after looking at the door or scouting.
- At least two possible routes are visually legible at actual gameplay camera. For non-color-vision or muted sound, important cues retain equivalent paths.
- First-time players, without an explanation, can identify the *dangerous-looking route* and the *plausible retreat* and experience the consequence as fair; the exact reward remains a surprise.

**Alternative when the game is exploratory rather than one-shot:** the dangerous gate remains for a later expedition, while the safe exit still banks this run's cargo. The design principle survives; don't artificially delete world content to make it match a proverb.

## Handoff

World WALKER / level-design consult [diegetic-strategy-design](../../references/design-mechanics/diegetic-strategy-design.md), [Risk–Reward Gate](../../references/design-mechanics/risk-reward-gate.md) and existing empirical gates. No actual build, user data or target save was changed. All gameplay checks `NOT ASSESSED`.
