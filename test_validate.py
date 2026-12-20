import unittest
from pathlib import Path
from validate import check

BASE = Path(__file__).parent / "examples"
NOTE = (BASE / "note.md").read_text(encoding="utf8")


class Cards(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(check(NOTE, BASE), [])

    def test_missing_fields(self):
        for title in ("Problem", "Evidence", "Difference", "Stop condition"):
            self.assertTrue(check(NOTE.replace(title, "Other"), BASE))

    def test_references(self):
        for ref in ("missing.md", "../README.md", "https://example.com/TODO", "#", "file:///x"):
            self.assertTrue(check(NOTE.replace("log.md", ref), BASE))

    def test_multiple_cards(self):
        self.assertTrue(check(NOTE + "\n## C-02 Other\n", BASE))

    def test_quoted_example(self):
        self.assertTrue(check(NOTE.replace("[Sample log](log.md)", "`[x](log.md)`"), BASE))
