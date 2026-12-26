# Balance Check

## Purpose

- Review tuning for fairness, pacing, and player feel.

## Trigger

- Use when numbers, difficulty, or pacing changed.

## Primary lane

- `game-designer`
- `economy-designer`
- `qa-regression`

## Inputs

- Tuning values
- Player feel notes
- Comparable targets
- Regression risk

## Steps

1. Identify which tuning values moved and intended player decisions; consult relevant `references/overlord/game-feel.md` cards. Use `/adversarial-playtest` for strategy collapse, exploit or dominant-loop risk.
2. For danger versus prize, cash-out, risky exploration, resource sacrifice or failure recovery, apply optional `references/design-mechanics/risk-reward-gate.md`: clarity, opt-in, reward fit, failure learning, viable safer route, anti-grind and meaningful skill. Check whether the new values still fit the intended experience.
3. For push-your-luck / game-show-like bank-or-continue decisions, consult `references/design-mechanics/bank-or-push.md` and compare secured vs endangered reward, option to stop, skill/uncertainty and fairness at each stage; no fixed payout ratio. Flag the smallest safe adjustment if the feel drifted.
4. In hidden bank-or-push decisions, `references/design-mechanics/diegetic-strategy-design.md` keeps internal risk calculations backstage. Players see a threatening gate and actual extraction route, not exact odds or hidden reward. Hand back the tuning risks and verification needs.

## Outputs

- Observations
- Balance risks
- Suggested adjustments

## Exit criteria

- The tuning decision is clear enough to implement or reject.

## Template

- `templates/balance-check-report.md`
