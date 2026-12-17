# OVERLORD executable examples

These are toy examples, not evidence about a user's game. Run from the studio root using a new output directory each time:

    python scripts/swarm_runner.py run --cases 100 --jobs 2 --seed 42 --check conservation --check bounds --out evidence/demo -- python examples/overlord/demo_adapter.py

Add --bug after the demo adapter path for an intentional duplication bug. The runner must fail and save the action trace under replay/. Replay on the fixed adapter using:

    python scripts/swarm_runner.py replay --case evidence/demo/replay/000000.json --out evidence/replay --check conservation --check bounds -- python examples/overlord/demo_adapter.py

For browser evidence, install Playwright and Chromium in a trusted test environment if not already available; from the studio root start:

    python -m http.server 8765 --bind 127.0.0.1

In a second terminal:

    node scripts/browser_evidence.mjs examples/overlord/browser-spec.json evidence/browser-demo

The output directory's parent must exist for the browser runner. It will fail or report BLOCKED if prerequisites are unavailable; check report.json and inspect all PNGs. Use game-specific selectors, real gameplay steps and assertions for actual projects. Do not expose a test server publicly.
