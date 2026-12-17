# OVERLORD operating model

An opt-in R&D and QA extension of the six-slot Codex studio, not a claim about the host's agent limit. Use the smallest profile that answers the question. An explicit high-intensity request selects a profile but does not waive destructive-operation, scope, privacy or spending approvals. If parallel tools are unavailable, execute serially and disclose it. No global agent settings are changed.

| Profile | Maximum active AI slots | Playable variants | Case target | Repair-wave cap |
| --- | ---: | ---: | ---: | ---: |
| light | 1 | 1 | 100 | 1 |
| studio | 3 | 2 | 500 | 3 |
| research | 6 | 4 | 1000 | 5 |
| overlord | 6 | 5 | 10000 | 10 |

These are planning ceilings/targets, not guaranteed runs or required counts. Lower to runtime capability and available compute. Set a wall-clock budget, concurrency, per-case timeout and storage ceiling up front; distinguish actual completed, failed, timed out and not run cases. Do not auto-retry beyond budget. Avoid nested uncontrolled agents; one owner per lane and one integrator. Keep independent QA separate from the implementer; if independent agents are unavailable mark review as non-independent. Checkpoint and close finished agents between waves. No destructive deletion of losing prototypes; preserve branches, commits or artifacts. Do not upload private traces or secrets.

## Waves

1. Control plane: read workspace instructions, baseline, hypotheses, acceptance criteria and explicit scope. Define independent reviewer, budget and stopping rules.
2. Explore: compare different small playable variants using matched seeds, fixed metrics and relevant design/art cards only.
3. Build: integrate chosen slice in isolated branch or ownership lanes. No simultaneous uncontrolled edits to the same files.
4. Red team: local deterministic property tests, hostile policies, stress cases, replay failures, repair and regression. Prefer CPU simulations for large volumes.
5. Independent empirical gate: real launch, meaningful gameplay inputs, screenshots inspected, performance under fixed settings and human-play status. A blocked required criterion prevents PASS. Stop at the agreed budget or completion; hand back raw evidence and remaining work.

## Research discipline

Use baseline + alternative + materially different third option where justified. Predeclare hypotheses and thresholds, do not move goalposts. Taguchi L4(2^3) example: (A,B,C) = (0,0,0), (0,1,1), (1,0,1), (1,1,0); screens main effects only, interactions may be aliased. Use replications and held-out seeds; do not infer causal certainty or optimize fun from a single scalar. Keep baseline, record rejected solutions, avoid changing multiple untracked factors. Kalman filtering is for noisy estimates when model assumptions hold, not hiding frame spikes; report raw measurements. Shannon entropy can flag strategy collapse, not prove fun. Check fairness, accessibility, cognitive load, sound, localization, economy, onboarding and maintainability, proportional to task scope. Include one deliberately unconventional feasible alternative and a skeptic in design review.

## Anti-shortcut policy

Never report completion from code inspection, file existence, agent self-report or compilation alone where real gameplay is required. No fake screenshots, placeholder assets masquerading as finished art, silent reductions in fidelity, bypassed assertions or modified requirements to pass. Explicitly label estimates, unrun tests, inferred assumptions and temporary assets. User's human experience remains decisive; bots find failure modes, not certify enjoyment. See references/overlord/empirical-protocol.md.
