"""Structural contract checks, not evidence of agent reasoning or game quality."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WW = ROOT / "references" / "world-walker"
EXPECTED = ['novelist','artist','anthropologist','archaeologist','ecologist','urban-planner','systems-engineer','economist','physicist','soundscape-designer','psychologist','behaviorist','director','wildcard','maintainer','curious-child','local-resident','futurist','exploration-director']

def read(path):
    return path.read_text(encoding="utf-8")

class WorldWalkerContract(unittest.TestCase):
    def test_cards_are_individually_loadable_and_indexed(self):
        index = read(WW / "README.md")
        indexed = re.findall(r"\]\(experts/([a-z-]+)\.md\)", index)
        actual = sorted(p.stem for p in (WW / "experts").glob("*.md"))
        self.assertCountEqual(indexed, EXPECTED)
        self.assertEqual(actual, sorted(EXPECTED))
        for name in EXPECTED:
            card = read(WW / "experts" / (name + ".md"))
            for heading in ("When to load", "Professional vocabulary", "Lens prompt (zh-TW)", "Deliverable", "Verification", "Sources"):
                self.assertIn("## " + heading, card, name)
            sources = card.split("## Sources", 1)[1]
            for sid in re.findall(r"\b[SC]\d+\b", sources):
                self.assertIn("- " + sid + " —", read(WW / "sources.md"))

    def test_routing_and_derived_views(self):
        for path in ("SKILL.md", "references/codex-first.md", "references/command-registry.md",
                     "commands/index.md", "runtime/dispatch-manifest.md", "workflows/help.md",
                     "README.md", "README.zh-TW.md"):
            text = read(ROOT / path)
            self.assertTrue("/world-walker" in text or "workflows/world-walker.md" in text, path)
        for path in ("commands/world-walker.md", "workflows/world-walker.md",
                     "templates/world-walker-report.md", "examples/world-walker/README.md"):
            self.assertTrue((ROOT / path).is_file(), path)

    def test_evidence_and_approval_boundary(self):
        protocol = read(WW / "field-protocol.md")
        for label in ("IMAGINED", "DOCUMENTED", "OBSERVED", "UNKNOWN", "BLOCKED", "NOT ASSESSED"):
            self.assertIn(label, protocol)
        self.assertIn("Default to discovery/read-only", protocol)
        self.assertIn("not independent", protocol)
        self.assertIn("remove-one-feature", protocol)
        self.assertIn("No automatic task promotion", protocol)
        self.assertIn("NOT ASSESSED", read(ROOT / "examples/world-walker/README.md"))

    def test_package_and_validation_integration(self):
        package = json.loads(read(ROOT / "skill-update.json"))
        for path in ("references", "commands", "workflows", "templates", "examples", "tests"):
            self.assertIn(path, package["package_paths"])
        for path in ("scripts/validate_studio.sh", "scripts/validate_studio.ps1"):
            self.assertIn("test_world_walker.py", read(ROOT / path))
        self.assertIn('"references"', read(ROOT / "scripts" / "install.py"))


class DiscoveryPacingContract(unittest.TestCase):
    def test_optional_route_and_specialist(self):
        protocol = read(WW / "discovery-pacing.md")
        for term in ("POI", "Discovery Pacing", "Curiosity-Driven Exploration", "NOT ASSESSED",
                     "route", "meaningful", "negative space", "counterexample"):
            self.assertIn(term.casefold(), protocol.casefold())
        self.assertIn("not a universal", protocol.lower())
        for path in ("SKILL.md", "workflows/world-walker.md", "workflows/team-level.md",
                     "references/world-walker/README.md", "commands/world-walker.md"):
            self.assertIn("discovery-pacing.md", read(ROOT / path), path)
        card = read(WW / "experts" / "exploration-director.md")
        for section in ("When to load", "Professional vocabulary", "Lens prompt (zh-TW)",
                        "Deliverable", "Verification", "Sources"):
            self.assertIn("## " + section, card)
        self.assertIn("D1", read(WW / "sources.md"))

    def test_requires_actual_game_and_allows_intentional_quiet(self):
        protocol = read(WW / "discovery-pacing.md")
        for phrase in ("negative space", "actual", "travel", "first visit",
                       "user", "representative", "no new", "stop"):
            self.assertIn(phrase.casefold(), protocol.casefold())
        example = read(ROOT / "examples" / "world-walker" / "discovery-pacing-case.md")
        self.assertIn("IMAGINED", example)
        self.assertIn("NOT ASSESSED", example)
        self.assertIn("no actual", example.lower())

if __name__ == "__main__":
    unittest.main()
