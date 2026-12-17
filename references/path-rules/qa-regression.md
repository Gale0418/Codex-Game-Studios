# QA Regression Path Rules

- Use deterministic tests with clear arrange/act/assert structure.
- Reproduce bugs before patching and keep repro steps short.
- Add regression coverage for fixes that can recur.
- Avoid hidden dependencies on external state, time, or environment drift.
- Retain original and minimized counterexamples. Do not waive missing required runtime evidence by changing the test or goal after the fact.
