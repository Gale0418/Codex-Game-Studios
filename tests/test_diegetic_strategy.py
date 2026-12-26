"""Contract tests for hidden designer proverbs and environmental strategy cues.

These checks do not test real gameplay or prove a new player's understanding.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references" / "design-mechanics"

def text(path):
    return (ROOT / path).read_text(encoding="utf-8")

class DiegeticStrategyTests(unittest.TestCase):
    def test_all_three_catalog_roots_forbid_player_proverb_leaks(self):
        for name in ("idiom-atlas.json", "world-proverbs.json", "global-strategy-index.json"):
            doc = json.loads((REF / name).read_text(encoding="utf-8"))
            self.assertEqual(doc["player_visibility_policy"],
                             "designer_only_never_render_proverbs_as_gameplay_hints", name)
            self.assertIn("諺語", doc["authoring_contract"])
            self.assertIn("玩家", doc["authoring_contract"])
            self.assertEqual(doc["diegetic_protocol"],
                             "references/design-mechanics/diegetic-strategy-design.md")
        self.assertEqual(len(json.loads((REF / "idiom-atlas.json").read_text(encoding="utf-8"))["cards"]), 162)
        self.assertEqual(len(json.loads((REF / "world-proverbs.json").read_text(encoding="utf-8"))["entries"]), 38)
        self.assertEqual(len(json.loads((REF / "global-strategy-index.json").read_text(encoding="utf-8"))["families"]), 14)

    def test_design_rules_hidden_but_world_consequences_fair(self):
        doc = text("references/design-mechanics/diegetic-strategy-design.md").lower()
        for required in ("designer-only", "no banner", "ominous", "optional",
                         "cleared", "one-use", "portal", "respawn", "save/reload",
                         "irreversible", "learnable", "accessibility", "unprimed",
                         "not assessed", "earned", "player-facing"):
            self.assertIn(required, doc, required)
        self.assertIn("NOT ASSESSED", text("examples/design-mechanics/ominous-gate.md"))

    def test_bank_or_push_does_not_order_a_popup_to_spoil_the_answer(self):
        bank = text("references/design-mechanics/bank-or-push.md")
        risk = text("references/design-mechanics/risk-reward-gate.md")
        self.assertIn("diegetic-strategy-design.md", bank)
        self.assertIn("diegetic-strategy-design.md", risk)
        self.assertNotIn("Show the prize, what can be lost", bank)
        self.assertNotIn("Check whether the bank button is ever", bank)
        self.assertIn("Do not reveal the prize", bank)

    def test_existing_lanes_route_without_native_command(self):
        for path in ("SKILL.md", "workflows/design-review.md",
                     "workflows/team-level.md", "workflows/balance-check.md",
                     "workflows/ux-review.md", "workflows/team-polish.md",
                     "workflows/adversarial-playtest.md", "references/product-polish.md"):
            self.assertIn("diegetic-strategy-design.md", text(path), path)
        for path in ("scripts/validate_studio.sh", "scripts/validate_studio.ps1"):
            self.assertIn("test_diegetic_strategy.py", text(path))
        self.assertNotIn("/diegetic-strategy", text("references/command-registry.md"))

    def test_local_links_and_no_real_game_claim(self):
        docs = [REF / "diegetic-strategy-design.md",
                REF / "bank-or-push.md", REF / "risk-reward-gate.md",
                REF / "README.md",
                ROOT / "examples" / "design-mechanics" / "ominous-gate.md"]
        for doc in docs:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                self.assertTrue((doc.parent / link.split("#")[0]).is_file(),
                                (str(doc), link))
        self.assertIn("No actual build", text("examples/design-mechanics/ominous-gate.md"))

if __name__ == "__main__":
    unittest.main()
