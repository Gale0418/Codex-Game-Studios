# Mining Feel Lab | 挖掘手感與垂直心理張力

Opt in for a digging/mining/drilling core action. Selective synthesis of existing [mining genre guidance](../genres/upstream/chipsets/mining.md), [rhythm guidance](../genres/upstream/chipsets/rhythm.md), [platformer input feel](../genres/upstream/chipsets/platformer.md), [game-feel cards](../overlord/game-feel.md), and [Risk–Reward Gate](risk-reward-gate.md). Original goal: **every repeated dig should have agency, material identity and visible consequence**; not every game needs a rhythm combo. In an archaeology/excavator game, a drill torque/heat/structural control loop may be a better identity than pickaxe rhythm.

## Design hypotheses

- Input choice: precise single-hit, steady drilling, charged strike, rhythmic timing sweet spot, alternative tool, quiet excavation. Use at most a few mutually distinct prototypes, not one overloaded default.
- Per-material identity: dirt, shale, crystal, reinforced ruin, unstable fracture, machine shell have distinct crack stages, hardness, tool compatibility, recoil, noise and particles. Consistent affordances and reliable feedback; sound alone is insufficient.
- Frame-independent timing: judge using game input timestamps and an appropriate audio/time clock, *not* raw rendered frame count. Record sampled input time, animation initiation, impact frame, material response and recovery. Handle fluctuating FPS, lost focus, input buffering and hold-to-dig accessibility if approved. Don't claim rhythm game fidelity from a single visual effect.
- Skill/risk tradeoff: fast destructive excavation may generate heat, consume fuel, trigger collapse or damage relics; careful excavation may preserve information, rare samples or safe passages. Both routes should remain meaningful. Risk and reward must be signaled before commitment and compared to safe alternatives.
- Progression reveal: new depth can unlock **a fundamentally new interaction or discovery**, not only bigger hit points or ore prices. Test the promised psychological curve: distant clue -> first excavation -> surprise -> use of newfound mechanic -> new unanswered question.
- Recovery: show damaged blocks and partial work where intended; ensure save/reload consistency, no unlimited duplicate ore, no broken terrain state, recoverable dead ends and legible return route.

## Real comparison matrix

| Candidate | Player input | Timing quality | Visible material feedback | Risk/cost | Meaningful discovery | Actual evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Steady drill | Hold / precision tool | Input-to-impact response | Layer crack / torque | Heat / wear | Carefully extracted relic | NOT ASSESSED |
| Timing strike | Press near marked timing window | Correct/early/late | Stronger impact and distinct cue | Failed-timing cost | Faster breakage | NOT ASSESSED |
| Alternative nonviolent method | Scan / disassemble | Task-time and information | Surface trace and damage state | Extra energy / less yield | Lore + structure preservation | NOT ASSESSED |

Set actual outcomes after running engine builds and matched seeds on intended hardware. Measure input latency, frame-time p50/p95/p99, strike-to-effect delay, repeat-action fatigue/comfort, drill rate, effective risk and retry burden. Don't invent performance or human-fun results. A 5-minute scripted test cannot certify the 1000th strike.

For major redesign, route via existing `/prototype-arena`; for implementation `/dev-story`; for visual and sound `/visual-lab` / `/team-audio`; for genuine gameplay `/empirical-verify`. Avoid copying another game's attacks, designs or art. A safe and slow path is valid; drill challenge should not demand repetitive strain.
