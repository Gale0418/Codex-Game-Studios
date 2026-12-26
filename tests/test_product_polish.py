"""Structural checks for optional product polish, not a game or agent eval."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ProductPolishTests(unittest.TestCase):
    def test_uses_existing_route_and_packaging(self):
        for path in ("SKILL.md", "references/codex-first.md", "workflows/team-polish.md",
                     "commands/team-polish.md", "README.md"):
            self.assertIn("product-polish.md", (ROOT / path).read_text(encoding="utf-8"), path)
        manifest = json.loads((ROOT / "skill-update.json").read_text(encoding="utf-8"))
        self.assertIn("references", manifest["package_paths"])
        self.assertIn("tests", manifest["package_paths"])
        self.assertIn('"references"', (ROOT / "scripts/install.py").read_text(encoding="utf-8"))

    def test_lenses_order_and_regression(self):
        text = (ROOT / "references/product-polish.md").read_text(encoding="utf-8")
        indexes = [text.index("### " + str(i) + ". " + label) for i, label in enumerate(
            ("Aesthetics", "Experience", "Desirability", "Delight"), 1)]
        self.assertEqual(indexes, sorted(indexes))
        for marker in ("Repair or revert", "human playtest", "No unverified candidate",
                       "BLOCKED/NOT ASSESSED", "without creator defenses"):
            self.assertIn(marker, text)
        self.assertIn("Earlier criteria preserved", (ROOT / "templates/team-polish-plan.md").read_text(encoding="utf-8"))

    def test_capability_boundaries_and_local_links(self):
        path = ROOT / "references/product-polish.md"
        text = path.read_text(encoding="utf-8")
        for marker in ("盡可能把你所有能力都用上", "not applicable + reason",
                       "unavailable/unauthorized", "serial fallback is not independent",
                       "Read-only scope remains read-only", "no alternate Done verdict",
                       "not native host commands"):
            self.assertIn(marker, text)
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if not link.startswith(("http://", "https://")):
                self.assertTrue((path.parent / link.split("#")[0]).is_file(), link)
        for rel in ("scripts/validate_studio.sh", "scripts/validate_studio.ps1"):
            self.assertIn("test_product_polish.py", (ROOT / rel).read_text(encoding="utf-8"))

class BoringPathAuditContractTests(unittest.TestCase):
    def test_existing_adversarial_route_uses_boring_path_protocol(self):
        workflow = (ROOT / "workflows/adversarial-playtest.md").read_text(encoding="utf-8")
        command = (ROOT / "commands/adversarial-playtest.md").read_text(encoding="utf-8")
        protocol = (ROOT / "references/overlord/boring-path-audit.md").read_text(encoding="utf-8")
        self.assertIn("boring-path-audit.md", workflow)
        self.assertIn("boring-path-audit.md", command)
        for term in ("AFK", "One-button", "Hoard-and-overlevel", "Counterexample", "human player", "NOT ASSESSED"):
            self.assertIn(term, protocol)

    def test_no_automatic_punishment_or_false_quality_claim(self):
        protocol = (ROOT / "references/overlord/boring-path-audit.md").read_text(encoding="utf-8")
        for term in ("legitimate high-skill", "idle/incremental", "accessibility", "intended core-loop", "held-out seeds", "not proof", "live"):
            self.assertIn(term, protocol)
        evidence = (ROOT / "templates/overlord-evidence.md").read_text(encoding="utf-8")
        self.assertIn("Optional boring-path audit", evidence)
        self.assertIn("Actual gameplay build", evidence)
        sample = (ROOT / "examples/overlord/boring-path-case.md").read_text(encoding="utf-8")
        self.assertIn("IMAGINED", sample)
        self.assertIn("NOT ASSESSED", sample)

if __name__ == "__main__":
    unittest.main()
