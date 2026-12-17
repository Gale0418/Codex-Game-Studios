#!/usr/bin/env python3
"""
Legacy filename: structural installation smoke test only, not end-to-end gameplay.
"""

import unittest
from pathlib import Path
import sys

repo_root = Path(__file__).resolve().parent.parent

class TestGameStudiosStructureSmoke(unittest.TestCase):
    def test_core_files_exist(self):
        self.assertTrue((repo_root / "SKILL.md").exists())
        self.assertTrue((repo_root / "README.zh-TW.md").exists())
        self.assertTrue((repo_root / "agents").exists())
        self.assertTrue((repo_root / "commands").exists())
        self.assertTrue((repo_root / "workflows").exists())

if __name__ == "__main__":
    unittest.main()
