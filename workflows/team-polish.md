# Team Polish

## Purpose

- Focus on polish, hardening, and final quality cleanup.

## Trigger

- Use when the feature works but needs refinement. If explicit Product Excellence / 四天王 or a single visual, UX, value or delight pass is requested, read `references/product-polish.md` and apply its selected game-specific passes. Ordinary polish stays lightweight.

## Primary lane

- `performance-analyst`
- `ui-ux`
- `qa-regression`

## Inputs

- Working feature
- Cleanup targets
- Risk notes
- Regression concerns

## Steps

1. Trim the rough edges without reopening the main design.
2. Focus on visible quality, stability, and consistency.
3. Keep the polish pass small enough to verify.
4. Report what still feels unfinished.
5. If the user requests long-term play or a pixel-art finish, select `references/design-mechanics/long-horizon-replayability.md` or `references/design-mechanics/pixel-perfect.md` as relevant; no invented hours, human fun or GPU results.
6. For explicit Product Excellence: freeze comparable baseline evidence, apply selected cumulative passes, actually launch/play/render/profile as applicable, and recheck earlier accepted criteria. Hand off the final build to existing empirical QA and independent review; do not turn polish into a self-certified gate.

For hidden strategy design, do not add explicit idiom titles, moral captions, strategy labels or numerical risk spoilers just for visual polish. Check `references/design-mechanics/diegetic-strategy-design.md`; protect ordinary UX/accessibility and the intended mystery.

## Outputs

- Cleanup list
- Risk notes
- Verification notes

## Exit criteria

- The feature is noticeably cleaner without adding new risk. For Product Excellence, required acceptance checks must pass on the final build, or report BLOCKED / NOT ASSESSED and a checkpoint; human enjoyment, accessibility or market success cannot be inferred from a structural test.

## Template

- `templates/team-polish-plan.md`
