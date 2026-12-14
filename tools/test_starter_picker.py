"""Keep the static first-run picker in sync with the published skill catalog."""
import json
import unittest

from build_starter_picker import ROOT, render


class StarterPicker(unittest.TestCase):
    def test_checked_in_page_is_current(self):
        content = (ROOT / "docs/skill-picker.html").read_text(encoding="utf-8")
        self.assertEqual(content, render())
        payload = content.split('<script type="application/json" id="inventory">', 1)[1].split("</script>", 1)[0]
        rows = json.loads(payload)
        actual = {p.parent.name for p in (ROOT/"skills").glob("*/SKILL.md")}
        self.assertEqual(len(rows), len(actual))
        self.assertEqual({row["id"] for row in rows}, actual)


if __name__ == "__main__":
    unittest.main()
