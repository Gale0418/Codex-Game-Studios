# Design Review

## Purpose

- Review game design for clarity, risk, and player impact.

## Trigger

- Use before implementation when a design decision is still soft.

## Primary lane

- `game-designer`
- `systems-designer`
- `creative-director`

## Inputs

- Design notes
- Player goals
- Constraints
- Comparable patterns

## Steps

1. Restate the design problem in plain terms.
2. Compare the likely player impact of each option. For international proverb/idiom requests use the shared 14-family `references/design-mechanics/global-strategy-index.json` and `references/design-mechanics/world-proverbs.md`; model complementarity by decision stage and conditions rather than assigning fixed contradictory camps. If the user asks to turn Chinese idioms or life-strategy proverbs into mechanics, consult `references/design-mechanics/idiom-atlas.md` and select only relevant player decisions; identify the original sense versus design metaphor. For high-risk rewards also load `references/design-mechanics/risk-reward-gate.md`.
3. When a proverb inspires the level, load `references/design-mechanics/diegetic-strategy-design.md`: **do not surface the proverb, strategy label, optimal answer or numerical risk grade to players**. Express the choice through environment, actions and consequences; make major irreversible loss learnable through established world rules. Call out risky assumptions and missing rules.
4. Recommend the cleanest direction for implementation.

## Outputs

- Strengths
- Concerns
- Recommendations

## Exit criteria

- The design has a clear direction and known risks.

## Template

- `templates/design-review-report.md`
