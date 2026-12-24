"""Structural checks for multilingual proverb integration; no claim of player-fun or cultural-origin proof."""
import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references" / "design-mechanics"

def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")

def load(name):
    return json.loads((REF / name).read_text(encoding="utf-8"))

class WorldProverbIntegrationTests(unittest.TestCase):
    def test_source_status_and_all_required_fields(self):
        world = load("world-proverbs.json")
        self.assertEqual(world["schema"], 1)
        entries = world["entries"]
        self.assertEqual(len(entries), 38)
        self.assertEqual(len({x["id"] for x in entries}), 38)
        self.assertEqual(len({(x["language_code"], x["original"]) for x in entries}), 38)
        statuses = Counter(x["lexical_evidence"]["status"] for x in entries)
        self.assertEqual(statuses, {"verified_phrase_and_sense": 25, "candidate_unverified": 13})
        self.assertGreaterEqual(len({x["language_code"] for x in entries}), 12)
        for item in entries:
            for key in ("id", "language_code", "language_zh", "original",
                        "meaning_zh", "strategy_family", "principle_id",
                        "decision_stage", "core_principle_zh",
                        "player_decision", "failure_risk"):
                self.assertIsInstance(item[key], str)
                self.assertTrue(item[key].strip(), (item["id"], key))
            self.assertTrue(item["complements"])
            self.assertTrue(item["linked_chinese"])
            ev = item["lexical_evidence"]
            if ev["status"] == "verified_phrase_and_sense":
                self.assertTrue(ev["url"].startswith("https://"))
                self.assertNotEqual(ev["source_kind"], "not_independently_verified")
                self.assertEqual(ev["checked_on"], "2026-12-24")
            else:
                self.assertIsNone(ev["url"])
                self.assertIsNone(ev["checked_on"])

    def test_single_fourteen_family_taxonomy_links_all_200(self):
        cn = load("idiom-atlas.json")["cards"]
        world = load("world-proverbs.json")["entries"]
        index = load("global-strategy-index.json")
        self.assertEqual(index["schema"], 1)
        self.assertEqual(index["catalogs"][0]["entries"], len(cn))
        self.assertEqual(index["catalogs"][1]["entries"], len(world))
        self.assertEqual(len(index["families"]), 14)
        cnmap = {x["id"]: x for x in cn}
        wmap = {x["id"]: x for x in world}
        self.assertEqual(set(index["families"][0]), {"id", "name_zh", "chinese_ids", "world_ids"})
        family_names = {c["name_zh"] for c in index["families"]}
        self.assertEqual(family_names, {c["category"] for c in cn})
        all_cn = []
        all_world = []
        for f in index["families"]:
            for cid in f["chinese_ids"]:
                self.assertEqual(cnmap[cid]["category"], f["name_zh"])
            for wid in f["world_ids"]:
                self.assertEqual(wmap[wid]["strategy_family"], f["name_zh"])
            all_cn += f["chinese_ids"]
            all_world += f["world_ids"]
        self.assertCountEqual(all_cn, list(cnmap))
        self.assertCountEqual(all_world, list(wmap))
        for item in world:
            for c in item["linked_chinese"]:
                self.assertEqual(cnmap[c["id"]]["phrase"], c["phrase"])

    def test_complements_are_conditional_and_not_false_opposites(self):
        world = load("world-proverbs.json")["entries"]
        index = {x["id"]: x for x in world}
        allowed = {"sequential_bank_or_push", "sequential_plan_and_confirm",
                   "synergy", "contextual_timing", "prepare_then_test",
                   "reinforcing_prevention", "reinforcing_accumulation",
                   "reinforcing_patience", "learn_and_retry", "causal_feedback",
                   "aftermath_reframing", "error_then_learning",
                   "knowledge_unlocks", "past_to_next_challenge",
                   "cultural_context", "cooperative_sharing",
                   "collective_intelligence", "efficiency_and_accumulation",
                   "stakeholder_and_aftermath"}
        for item in world:
            for edge in item["complements"]:
                self.assertIn(edge["id"], index)
                self.assertNotEqual(item["id"], edge["id"])
                self.assertIn(edge["relation"], allowed)
                self.assertTrue(edge["context"].strip())
                backward = [x for x in index[edge["id"]]["complements"]
                            if x["id"] == item["id"] and x["relation"] == edge["relation"]]
                self.assertTrue(backward, (item["id"], edge["id"]))
        risk = index["W001"]
        bank = index["W005"]
        self.assertEqual(risk["original"], "Chi non risica non rosica")
        self.assertIn("W005", [x["id"] for x in risk["complements"]])
        self.assertIn("W001", [x["id"] for x in bank["complements"]])
        self.assertNotEqual(risk["decision_stage"], bank["decision_stage"])
        self.assertEqual(bank["decision_stage"], "撤離點")

    def test_game_show_example_is_explicitly_fictional(self):
        doc = (REF / "bank-or-push.md").read_text(encoding="utf-8")
        for term in ("FICTIONAL POINTS", "100,000", "1,000,000",
                     "10%", "p > 0.10", "no actual", "risk-neutral",
                     "skill", "NOT ASSESSED", "bank", "continue"):
            self.assertIn(term.lower(), doc.lower(), term)
        risk = (REF / "risk-reward-gate.md").read_text(encoding="utf-8")
        self.assertIn("not opposites", risk.lower())
        self.assertIn("bank-or-push.md", risk)

    def test_documentation_and_validators_use_existing_workflows(self):
        docs = ("SKILL.md", "references/design-mechanics/README.md",
                "workflows/design-review.md", "workflows/balance-check.md",
                "workflows/adversarial-playtest.md", "README.zh-TW.md")
        for path in docs:
            s = read(path)
            self.assertTrue("world-proverbs" in s or "bank-or-push" in s
                            or "global-strategy-index" in s, path)
        for validator in ("scripts/validate_studio.sh", "scripts/validate_studio.ps1"):
            self.assertIn("test_world_proverbs.py", read(validator))
        self.assertNotIn("/world-proverbs", read("references/command-registry.md"))
        pack = json.loads(read("skill-update.json"))
        self.assertIn("references", pack["package_paths"])
        self.assertIn("tests", pack["package_paths"])

    def test_relative_links_have_targets(self):
        for file in (REF / "world-proverbs.md", REF / "global-provenance.md",
                     REF / "bank-or-push.md", REF / "README.md"):
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                self.assertTrue((file.parent / link.split("#")[0]).is_file(),
                                (file.name, link))

if __name__ == "__main__":
    unittest.main()
