"""Tests für uebernehmen.py. Start: python3 -m unittest test_uebernehmen -v"""
import tempfile
import unittest
from pathlib import Path

import uebernehmen as u


def repo(t):
    p = Path(t) / "projekt"
    (p / ".git").mkdir(parents=True)
    return p


class Uebernehmen(unittest.TestCase):
    def test_leeres_repo_bekommt_alles(self):
        with tempfile.TemporaryDirectory() as t:
            p = repo(t)
            u.main([str(p), "--schreiben"])
            for rel in u.ALLGEMEIN + u.PROJEKT + ["CLAUDE.md"]:
                self.assertTrue((p / rel).exists(), rel)
            self.assertEqual((p / ".claude/agents/tester.md").read_text(),
                             (u.VORLAGE / ".claude/agents/tester.md").read_text())

    def test_vorschau_schreibt_nichts(self):
        with tempfile.TemporaryDirectory() as t:
            p = repo(t)
            u.main([str(p)])
            self.assertEqual([x.name for x in p.iterdir()], [".git"])

    def test_projektdateien_bleiben(self):
        with tempfile.TemporaryDirectory() as t:
            p = repo(t)
            (p / "docs").mkdir()
            (p / "docs/SECURITY.md").write_text("mein Konzept")
            u.main([str(p), "--schreiben"])
            self.assertEqual((p / "docs/SECURITY.md").read_text(), "mein Konzept")

    def test_allgemeine_dateien_werden_aktualisiert(self):
        with tempfile.TemporaryDirectory() as t:
            p = repo(t)
            (p / ".claude/agents").mkdir(parents=True)
            (p / ".claude/agents/tester.md").write_text("alt")
            u.main([str(p), "--schreiben"])
            self.assertNotEqual((p / ".claude/agents/tester.md").read_text(), "alt")

    def test_claude_md_teil_b_bleibt(self):
        with tempfile.TemporaryDirectory() as t:
            p = repo(t)
            (p / "CLAUDE.md").write_text("# alt\n\nalter Teil A\n\n" + u.TEIL_B + "\n\nMEIN STECKBRIEF\n")
            u.main([str(p), "--schreiben"])
            s = (p / "CLAUDE.md").read_text()
            self.assertIn("MEIN STECKBRIEF", s)
            self.assertNotIn("alter Teil A", s)
            self.assertIn("### Unverhandelbar", s)
            self.assertEqual(s.count(u.TEIL_B), 1)

    def test_alte_claude_md_ohne_teile_geht_nicht_verloren(self):
        with tempfile.TemporaryDirectory() as t:
            p = repo(t)
            (p / "CLAUDE.md").write_text("Regel X: nie Y")
            u.main([str(p), "--schreiben"])
            s = (p / "CLAUDE.md").read_text()
            self.assertIn("Regel X: nie Y", s)
            self.assertIn("### Unverhandelbar", s)

    def test_zweiter_lauf_aendert_nichts(self):
        with tempfile.TemporaryDirectory() as t:
            p = repo(t)
            u.main([str(p), "--schreiben"])
            aktionen = {a for _, a, _ in u.plane(p)}
            self.assertTrue(aktionen <= {"gleich", "behalten"}, aktionen)

    def test_kein_git_repo(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(u.main([t]), 1)


if __name__ == "__main__":
    unittest.main()
