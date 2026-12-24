"""Structural quality checks for the optional design-mechanics library.

These tests validate data integrity/routing, not actual gameplay, enjoyment, or dictionary-wide accuracy.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references" / "design-mechanics"
ATLAS = REF / "idiom-atlas.json"

def read(path):
    return (ROOT / path).read_text(encoding="utf-8")

class GameMechanicsContractTests(unittest.TestCase):
    def test_atlas_is_unique_and_explicit_about_dictionary_status(self):
        data = json.loads(ATLAS.read_text(encoding="utf-8"))
        self.assertEqual(data["schema"], 1)
        cards = data["cards"]
        self.assertGreaterEqual(len(cards), 150)
        self.assertGreaterEqual(len({x["category"] for x in cards}), 12)
        self.assertEqual(len({x["id"] for x in cards}), len(cards))
        self.assertEqual(len({x["phrase"] for x in cards}), len(cards))
        self.assertIn("不是所有成語", data["note"])
        checked = 0
        sayings = 0
        for card in cards:
            self.assertTrue(all(card.get(k) for k in ("id", "phrase", "category", "form", "design_interpretation", "design_guardrail")))
            evidence = card["lexical_evidence"]
            self.assertIn(evidence["status"], ("教育部成語典已核對", "未逐條核典"))
            if evidence["status"] == "教育部成語典已核對":
                self.assertTrue(evidence["url"].startswith("https://dict.idioms.moe.edu.tw/"))
                checked += 1
            else:
                self.assertIsNone(evidence["url"])
            if "俗諺" in card["form"]:
                sayings += 1
        self.assertEqual(checked, 12)
        self.assertGreater(sayings, 0)
        phrases = {x["phrase"]: x for x in cards}
        self.assertIn("富貴險中求", phrases)
        self.assertIn("俗諺", phrases["富貴險中求"]["form"])
        for p in ("急流勇退", "破釜沉舟", "背水一戰", "塞翁失馬",
                  "殺雞取卵", "竭澤而漁", "聚沙成塔", "以逸待勞",
                  "守株待兔", "鷸蚌相爭", "別有洞天"):
            self.assertIn(p, phrases)

    def test_human_index_matches_structured_catalog(self):
        cards = json.loads(ATLAS.read_text(encoding="utf-8"))["cards"]
        md = (REF / "idiom-atlas.md").read_text(encoding="utf-8")
        self.assertIn("不是漢語所有成語", md)
        for card in cards:
            self.assertIn("| " + card["phrase"], md)
            self.assertIn(card["design_interpretation"], md)
            self.assertIn(card["design_guardrail"], md)
        self.assertEqual(md.count("†"), sum(bool(x["lexical_evidence"]["url"]) for x in cards) + 1)

    def test_risk_choice_has_failure_learning_and_real_evidence_gate(self):
        risk = (REF / "risk-reward-gate.md").read_text(encoding="utf-8").casefold()
        for phrase in ("opt-in", "telegraph", "failure-with-learning",
                       "safe", "anti-grind", "not assessed", "human",
                       "no automatic fail-to-win", "approval"):
            self.assertIn(phrase, risk)
        long_run = (REF / "long-horizon-replayability.md").read_text(encoding="utf-8").casefold()
        for phrase in ("shannon entropy is not fun", "not assessed",
                       "synergy matrix", "dominant", "human"):
            self.assertIn(phrase, long_run)

    def test_optional_domain_gates_reject_unobserved_gameplay(self):
        mining = (REF / "mining-feel-lab.md").read_text(encoding="utf-8").casefold()
        for phrase in ("frame-independent", "input choice", "per-material identity", "not assessed"):
            self.assertIn(phrase, mining)
        boss = (REF / "boss-readability.md").read_text(encoding="utf-8").casefold()
        for phrase in ("telegraph", "active frames", "recovery", "counterplay",
                       "fps", "not assessed"):
            self.assertIn(phrase, boss)
        pixels = (REF / "pixel-perfect.md").read_text(encoding="utf-8").casefold()
        for phrase in ("integer scale", "nearest-neighbor", "dpi", "not assessed"):
            self.assertIn(phrase, pixels)
        example = read("examples/design-mechanics/lost-earth.md")
        self.assertIn("IMAGINED", example)
        self.assertIn("NOT ASSESSED", example)

    def test_installed_route_contract_kept_small_and_optional(self):
        for filename in ("README.md", "idiom-atlas.md", "idiom-atlas.json", "sources.md",
                         "risk-reward-gate.md", "mining-feel-lab.md", "boss-readability.md",
                         "long-horizon-replayability.md", "pixel-perfect.md"):
            self.assertTrue((REF / filename).is_file(), filename)
        self.assertIn("design-mechanics/README.md", read("SKILL.md"))
        self.assertIn("design-mechanics/README.md", read("references/genres/README.md"))
        for w in ("design-review", "balance-check", "prototype-arena", "team-combat",
                  "team-level", "visual-lab", "adversarial-playtest", "team-polish"):
            self.assertIn("design-mechanics/", read("workflows/" + w + ".md"))
        self.assertNotIn("/idiom-design", read("references/command-registry.md"))
        for validator in ("scripts/validate_studio.sh", "scripts/validate_studio.ps1"):
            self.assertIn("test_design_mechanics.py", read(validator))
        package = json.loads(read("skill-update.json"))
        for directory in ("references", "examples", "tests"):
            self.assertIn(directory, package["package_paths"])

    def test_links_in_new_docs_are_valid(self):
        docs = [*REF.glob("*.md"), ROOT / "examples" / "design-mechanics" / "lost-earth.md"]
        for doc in docs:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                dest = doc.parent / link.split("#")[0]
                self.assertTrue(dest.is_file(), str(doc) + ": " + link)

if __name__ == "__main__":
    unittest.main()
