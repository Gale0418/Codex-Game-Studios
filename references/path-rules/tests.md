# Tests Path Rules

- Use deterministic tests with clear arrange/act/assert structure.
- Add regression coverage for bug fixes.
- Keep fixtures and setup explicit.
- Avoid hidden dependencies on external state.
- Regression tests must demonstrate failing-before/passing-after behavior when the broken version is available; otherwise state why it was not assessed.
- For seed-based tests, retain original seed, actual input trace, build/environment and failing assertions; include held-out seeds. No fake passing assertions.
