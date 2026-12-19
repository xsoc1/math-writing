from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from read_section import read, section


class ReferenceTests(unittest.TestCase):
    def test_subsections_and_examples(self):
        text = "# A\n## B\n1\n### C\n~~~\n# D\n~~~\n> ## E\n2\n## F\n3"
        self.assertEqual(section(text, "b"), "## B\n1\n### C\n~~~\n# D\n~~~\n> ## E\n2")

    def test_no_fallback_to_whole_file(self):
        for title in ("other", "B"):
            with self.assertRaises(ValueError):
                section("# A\n## B\n1\n## B\n2", title)
        with self.assertRaises(ValueError):
            read("references/../SKILL.md")

    def test_real_reference_links(self):
        for target in (
            "references/research-standards.md#复核与引文附录",
            "references/structured-notes.md#阅读站归类",
            "references/typesetting.md#pdf-书签与交叉链接",
        ):
            file, title = target.split("#")
            excerpt = read(target)
            heading = excerpt.splitlines()[0].lstrip("# ").casefold()
            self.assertEqual(heading.replace(" ", "-"), title.casefold())
            self.assertIn(excerpt, read(file))
            self.assertLess(len(excerpt), len(read(file)))
