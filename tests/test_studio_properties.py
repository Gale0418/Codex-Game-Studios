"""從重播、路由及打包的舊反例檢查輸入邊界。只使用標準函式庫。"""
import itertools
import json
from pathlib import Path
import random
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import generate_dispatch_manifest as registry
import skill_update as updater
import swarm_runner as runner


class TraceProperties(unittest.TestCase):
    def test_typed_replay_round_trip_and_mutations(self):
        rng = random.Random(20261226)
        values = [None, False, True, 0, 1, 0.0, 1.0, "0", "動作", [], {}]
        for left, right in itertools.product(values, repeat=2):
            # 欄位順序無關，陣列位置和葉節點型別不可替換。
            branch = rng.randrange(5)
            expected = [{"動作": [{"值": left}] * branch + [left], "次序": 0}]
            observed = [{"次序": 0, "動作": [{"值": left}] * branch + [right]}]
            out = json.dumps({"checks": {"ok": True}, "actions": observed})
            if type(left) is type(right) and left == right:
                obj, failed = runner.classify(out, ["ok"], {"actions": expected})
                self.assertEqual(failed, [])
                self.assertEqual(obj["actions"], expected)
            else:
                with self.assertRaises(ValueError, msg=out):
                    runner.classify(out, ["ok"], {"actions": expected})

    def test_replay_requires_evidence(self):
        raw = {"case_id": 1, "seed": 2, "policy": "replay"}
        for value in [raw, dict(raw, actions=[]), dict(raw, actions=[1], policy="  ")]:
            with self.assertRaises(ValueError):
                runner.validate_case(value)

    def test_no_ambiguous_or_unwritable_evidence(self):
        for value in ('{"ok":false,"ok":true}', "NaN", "Infinity", "-1e999", r'"\ud800"'):
            for depth in range(6):
                with self.assertRaises(ValueError, msg=(value, depth)):
                    runner.load("[" * depth + value + "]" * depth)
        for status in [False, True]:
            output = json.dumps({"actions": ["跳"], "checks": {"ok": status}})
            self.assertEqual(runner.classify(output, ["ok"], {})[1], [] if status else ["ok"])

    def test_required_checks_cannot_be_satisfied_by_truthy_values(self):
        ids = ["inventory", "save", "flow"]
        for values in itertools.product((True, False, None, 1, "true"), repeat=len(ids)):
            checks = {key: val for key, val in zip(ids, values) if val is not None}
            payload = json.dumps({"checks": checks, "actions": [1]})
            if all(type(v) is bool for v in values):
                _, failed = runner.classify(payload, ids, {})
                self.assertEqual(failed, sorted(k for k, v in checks.items() if not v))
            else:
                with self.assertRaises(ValueError, msg=checks):
                    runner.classify(payload, ids, {})

    def test_log_budget_preserves_exact_prefix_and_flags_only_overflow(self):
        with tempfile.TemporaryDirectory() as temp:
            files = [Path(temp) / name for name in ("out", "err")]
            for cap in (0, 1, 1024, 4096):
                for left, right in itertools.product({0, 1, max(0, cap - 1), cap, cap + 1}, repeat=2):
                    source = b"a" * left + b"b" * right
                    files[0].write_bytes(source[:left])
                    files[1].write_bytes(source[left:])
                    self.assertEqual(runner.cap_logs(files, cap), len(source) > cap)
                    self.assertEqual(b"".join(f.read_bytes() for f in files), source[:cap])
                    self.assertFalse(runner.cap_logs(files, cap))


class RegistryProperties(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for directory in ("references", "commands", "workflows", "runtime"):
            (self.root / directory).mkdir()
        self.entry = registry.CommandEntry("/one", ["/two"], "workflows/one.md", "play")
        self.data = {"Design": [self.entry]}
        self.headings = [f"## {name}" for name in registry.REQUIRED_WORKFLOW_SECTIONS]
        for stem in ("one", "two"):
            (self.root / f"commands/{stem}.md").touch()
            (self.root / f"workflows/{stem}.md").write_text("\n".join(self.headings), encoding="utf-8")
        self.assertEqual(registry.validate_registry_structure(self.root, self.data), [])

    def test_all_routes_require_exact_headings(self):
        for name in ("one", "two"):
            path = self.root / f"workflows/{name}.md"
            for i in range(len(self.headings)):
                changed = self.headings.copy()
                changed[i] += " extra"
                path.write_text("\n".join(changed), encoding="utf-8")
                self.assertTrue(registry.validate_registry_structure(self.root, self.data), (name, i))
            path.unlink()
            self.assertTrue(registry.validate_registry_structure(self.root, self.data))
            path.write_text("\n".join(self.headings), encoding="utf-8")

    def test_alias_and_canonical_names_are_globally_unique(self):
        for name in ("/one", "/two", "/ONE", "/TWO"):
            duplicate = registry.CommandEntry(name, [], "workflows/one.md", "play")
            errors = registry.validate_registry_structure(self.root, dict(self.data, Build=[duplicate]))
            self.assertTrue(any("duplicate" in e for e in errors), errors)

    def test_invalid_input_does_not_publish_derived_files(self):
        targets = [self.root / "commands/index.md", self.root / "runtime/dispatch-manifest.md"]
        for path in targets:
            path.write_bytes(b"original")
        source = self.root / "references/command-registry.md"
        header = "## Design\n| Command | Aliases | Workflow | Routing |\n| --- | --- | --- | --- |\n"
        row = "| /one | /two | workflows/one.md | play |"
        for candidate in (
            "", header + row.replace(" play |", ""), header + row.replace("/two", "/one"),
            header + row.replace("/two", "/two,,"), header.replace("---", "-") + row,
            header.replace("Routing", "Other") + row, header.splitlines()[0] + "\n" + row,
        ):
            source.write_text(candidate, encoding="utf-8")
            with patch.object(sys, "stderr"):
                self.assertNotEqual(registry.main(["--root", str(self.root), "--write"]), 0)
            self.assertEqual([p.read_bytes() for p in targets], [b"original"] * 2)


class InventoryProperties(unittest.TestCase):
    def test_permutations_and_unicode_collision(self):
        names = ["a", "A", "ß", "ss", "中文", "a/b", "A/B", updater.MARKER.upper()]
        for group in itertools.product(names, repeat=3):
            folded = {name.casefold() for name in (*group, updater.MARKER)}
            if len(folded) == 4:
                updater.check_unique_paths(group)
            else:
                with self.assertRaises(ValueError, msg=group):
                    updater.check_unique_paths(group)


if __name__ == "__main__":
    unittest.main()
