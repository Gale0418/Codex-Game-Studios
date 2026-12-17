"""Executable harness contract tests, not a game acceptance test."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "scripts" / "swarm_runner.py"
DEMO = ROOT / "examples" / "overlord" / "demo_adapter.py"


class OverlordRunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def run_adapter(self, name, mode="run", extras=(), command=None, checks=("conservation", "bounds")):
        out = self.root / name
        args = [sys.executable, str(RUNNER), mode, "--out", str(out)]
        for check in checks:
            args += ["--check", check]
        args += list(extras) + ["--"] + (command or [sys.executable, str(DEMO)])
        p = subprocess.run(args, capture_output=True, text=True, timeout=25, cwd=ROOT)
        return p, out

    def read(self, path):
        return json.loads(path.read_text(encoding="utf-8"))

    def test_seeded_batch_and_exact_replay(self):
        p, out = self.run_adapter("batch", extras=["--cases", "6", "--jobs", "2",
            "--seed", "123", "--policy", "random", "--policy", "greedy"])
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.read(out / "summary.json")["counts"]["pass"], 6)
        first = self.read(out / "results/000000.json")
        p, replay = self.run_adapter("repeat", mode="replay", extras=["--case", str(out / first["replay"])])
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(first["adapter_result"], self.read(replay / "results/000000.json")["adapter_result"])

    def test_bug_is_failure_and_trace_survives_fix(self):
        p, out = self.run_adapter("bug", extras=["--cases", "2"],
                                   command=[sys.executable, str(DEMO), "--bug"])
        self.assertEqual(p.returncode, 1)
        self.assertEqual(self.read(out / "summary.json")["counts"]["fail"], 2)
        first = self.read(out / "results/000000.json")
        self.assertIn("conservation", first["failed_checks"])
        p, fixed = self.run_adapter("fixed", mode="replay",
                                   extras=["--case", str(out / first["replay"])])
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(self.read(fixed / "results/000000.json")["adapter_result"]["checks"]["conservation"])

    def test_nonzero_malformed_missing_and_fake_checks(self):
        scripts = ["raise SystemExit(7)", "print('not json')",
                   "print('{\"checks\":{\"conservation\":true},\"actions\":[1]}')",
                   "print('{\"checks\":{\"conservation\":\"true\",\"bounds\":true},\"actions\":[1]}')",
                   "print('{\"checks\":{\"conservation\":true,\"bounds\":true},\"actions\":[]}')"]
        for i, script in enumerate(scripts):
            with self.subTest(script=script):
                p, out = self.run_adapter(f"invalid{i}", extras=["--cases", "1"],
                                           command=[sys.executable, "-c", script])
                self.assertEqual(p.returncode, 1)
                self.assertEqual(self.read(out / "summary.json")["counts"]["error"], 1)

    def test_timeout_and_deadline_report_unrun(self):
        p, out = self.run_adapter("timeout", extras=["--cases", "4", "--timeout", "1", "--max-seconds", "1"],
                                  command=[sys.executable, "-c", "import time; time.sleep(5)"])
        self.assertEqual(p.returncode, 1)
        counts = self.read(out / "summary.json")["counts"]
        self.assertEqual(counts["timeout"], 1)
        self.assertEqual(counts["not_run"], 3)

    def test_output_limit_and_existing_directory(self):
        p, out = self.run_adapter("large", extras=["--cases", "1", "--max-output-bytes", "1024"],
                                  command=[sys.executable, "-c", "print('x'*4096)"])
        self.assertEqual(p.returncode, 1)
        self.assertLessEqual((out / "logs/000000.stdout").stat().st_size, 1024)
        before = (out / "summary.json").read_bytes()
        p, _ = self.run_adapter("large", extras=["--cases", "1"])
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(before, (out / "summary.json").read_bytes())

    def test_replay_rejects_adapter_ignoring_trace(self):
        case = self.root / "case.json"
        case.write_text('{"case_id":0,"seed":1,"policy":"random","actions":[1]}', encoding="utf-8")
        p, out = self.run_adapter("wrong_trace", mode="replay", extras=["--case", str(case)],
            command=[sys.executable, "-c", "print('{\"checks\":{\"conservation\":true,\"bounds\":true},\"actions\":[2]}')"])
        self.assertEqual(p.returncode, 1)
        self.assertEqual(self.read(out / "summary.json")["counts"]["error"], 1)


if __name__ == "__main__":
    unittest.main()
