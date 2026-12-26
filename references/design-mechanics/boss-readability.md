# Boss Readability Matrix | 巨獸招式的公平挑戰

Optional when a game actually features bosses or elite threats; **never require seven bosses or a boss rush** in an archaeology, exploration or cozy project. Use existing [team-combat](../../workflows/team-combat.md), [Visual Lab](../../workflows/visual-lab.md), [Empirical Verify](../../workflows/empirical-verify.md), [Game Feel](../overlord/game-feel.md) and [risk-reward](risk-reward-gate.md).

## Mechanical state model

1. **Telegraph / Wind-up（前搖）**: distinct shape, posture, motion, light, audio and environmental cause signal *which* attack and where it originates. If the attack emerges from the floor, a visible/visible-alternative ground signal must precede impact within the intended reaction skill envelope. Avoid color-only cues.
2. **Active Frames（有效打擊）**: server/engine state, hitbox/hurtbox and visuals correspond; hazards stay consistent across FPS, collision resolution and window transitions. No off-camera instantaneous damage without anticipatory cue.
3. **Recovery / Punish Window（收招與反擊）**: player can see a consistent opportunity to dodge, escape, reposition or exploit a weakness; not every attack must enable free damage, but counters must be learnable.
4. **Counterplay（反制）**: multiple appropriately viable responses (jump, duck, block, steer, change depth, manipulate environment, use tool) where genre supports it. Choices should reward skill, timing and planning rather than trial-and-error guessing only.
5. **Phase and learning**: phase transitions must add interpretable variation; preserve visual/audio signatures, escalate measured difficulty with meaningful new rules rather than HP inflation. Repeated deaths should teach the attack, not reveal an arbitrary unseen rule.

## Per-boss test matrix

| Move / phase | Wind-up cue + timing | Active hitbox/time | Recovery/window | Valid counter(s) | Failure cause | Readability, frame-rate & accessibility evidence |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | NOT ASSESSED |

Test idle, movement, maximum camera offset, different distances/speeds, overlaps with other hazards, degraded FPS, reduced motion, muted audio and accessible cues. Record seed, input timestamps, exact build, captured gameplay and raw hit logs. Include wrong-choice cases and successful correct counterexamples, novice/expert play when available. Don't claim fairness or playability from reading code or one screenshot. Sampled tests aren't mathematical proof. A fight without meaningful reward or learning is a design gap, but no arbitrary boss-count target.

## Specific hypotheses, not copied enemy designs

- **Downward charging creature**: show lowered head and committed travel lane, allowing an observable dodge, optional vertical mobility and meaningful punish window.
- **Subsurface emergent threat**: ground tremor/deformation/sound-caption indicate future emergence point, preserving time for a player to relocate.
These are general attack communication patterns, **not** instructions to clone other games' specific boss identity or art.
