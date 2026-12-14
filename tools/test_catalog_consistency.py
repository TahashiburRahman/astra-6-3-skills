"""Guard agreement between live skills, the finder, categories, and pack coverage."""
import json
from pathlib import Path
import re
import unittest

from find_skills import catalog

ROOT = Path(__file__).resolve().parents[1]


class CatalogConsistency(unittest.TestCase):
    def test_all_live_skills_are_discoverable(self):
        entrypoints = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
        rendered = set(re.findall(
            r"\]\(skills/([a-z0-9-]+)/SKILL\.md\)", (ROOT / "CATALOG.md").read_text()
        ))
        categories = json.loads((ROOT / "categories.json").read_text())
        assignments = [skill for row in categories for skill in row["skills"]]
        self.assertEqual(len(assignments), len(set(assignments)), "duplicate category membership")
        self.assertEqual(set(assignments), entrypoints)
        self.assertEqual(rendered, entrypoints)
        self.assertEqual(set(catalog(ROOT)), entrypoints)

    def test_packs_cover_live_inventory(self):
        entrypoints = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
        packs = json.loads((ROOT / "packs.json").read_text())
        self.assertEqual({name for pack in packs.values() for name in pack["skills"]}, entrypoints)

    def test_archive_and_restore_are_separate(self):
        active = set(catalog(ROOT))
        archived = re.findall(
            r"^\| `([a-z0-9-]+)` \| v[0-9.]+ \|$", (ROOT / "docs" / "ARCHIVE.md").read_text(), re.M
        )
        restored = re.findall(
            r"^\| \[([a-z0-9-]+)\]\(", (ROOT / "docs" / "RESTORED-GUIDES.md").read_text(), re.M
        )
        self.assertTrue(archived)
        self.assertEqual(sorted(set(archived)), archived)
        self.assertFalse(active.intersection(archived))
        self.assertTrue(restored and set(restored) <= active)
        packs = json.loads((ROOT / "packs.json").read_text())
        self.assertEqual(set(packs["astra-skills-lab"]["skills"]), active)


if __name__ == "__main__":
    unittest.main()
