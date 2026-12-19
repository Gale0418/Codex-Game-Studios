"""Optional integration test. Requires Playwright and its Chromium browser."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import tempfile
import threading
import unittest

RUNNER = Path(__file__).resolve().parents[1] / "scripts" / "browser_evidence.mjs"


class Fixture(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(b"""<button onclick="setTimeout(() => {
          this.textContent='1'; this.setAttribute('data-tick','done');
          document.body.appendChild(document.createElement('aside')).textContent='ready';
        }, 250)">0</button>""")


class BrowserEvidence(unittest.TestCase):
    def test_delayed_tick_and_permanent_mismatch(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), Fixture) as server, tempfile.TemporaryDirectory() as tmp:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                spec = Path(tmp) / "spec.json"
                out = Path(tmp) / "out"
                spec.write_text(json.dumps({
                    "url": f"http://127.0.0.1:{server.server_port}/",
                    "phases": [{
                        "id": "tick",
                        "actions": [{"kind": "click", "selector": "button"}],
                        "assertions": [
                            {"kind": "text", "selector": "button", "expected": "1"},
                            {"kind": "attribute", "selector": "button", "name": "data-tick", "expected": "done"},
                            {"kind": "visible", "selector": "aside", "expected": True},
                            {"kind": "count", "selector": "aside", "expected": 1},
                            {"kind": "text", "selector": "button", "expected": "never"},
                        ],
                    }],
                }), encoding="utf-8")
                proc = subprocess.run(["node", RUNNER, spec, out], timeout=35, capture_output=True)
                self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
                report = json.loads((out / "report.json").read_text(encoding="utf-8"))
                self.assertEqual(report["errors"], [])
                checks = report["phases"][0]["assertions"]
                self.assertEqual([c["pass"] for c in checks], [True]*4 + [False])
                self.assertEqual(checks[-1]["observed"], "1")
            finally:
                server.shutdown()


if __name__ == "__main__":
    unittest.main()
