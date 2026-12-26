"""Tests für uebernehmen.py. Aufruf: python3 -m unittest vorlage/test_uebernehmen.py -v"""

import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import uebernehmen  # noqa: E402


class TestUebernehmen(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = pathlib.Path(self._tmp.name)
        (self.repo / ".git").mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def test_leeres_repo_bekommt_alle_dateien_und_claude_md(self):
        bericht = dict((p, s) for s, p in uebernehmen.uebernehmen(self.repo))
        for rel in uebernehmen.vorlagen_dateien():
            self.assertTrue((self.repo / rel).exists(), rel)
        claude = (self.repo / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertIn("## Teil A", claude)
        self.assertIn("## Teil B", claude)
        self.assertEqual(bericht["CLAUDE.md"], "neu")

    def test_zweiter_lauf_aendert_nichts(self):
        uebernehmen.uebernehmen(self.repo)
        bericht = uebernehmen.uebernehmen(self.repo)
        self.assertTrue(all(s == "gleich" for s, _ in bericht), bericht)

    def test_teil_b_bleibt_erhalten(self):
        (self.repo / "CLAUDE.md").write_text(
            "# Kopf\n\n## Teil A – alt\n\nalte Regel\n\n## Teil B – dieses Projekt\n\nmein Wissen\n",
            encoding="utf-8")
        uebernehmen.uebernehmen(self.repo)
        claude = (self.repo / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertTrue(claude.startswith("# Kopf\n"))
        self.assertNotIn("alte Regel", claude)
        self.assertIn("Erst prüfen, dann hochladen", claude)
        self.assertTrue(claude.endswith("## Teil B – dieses Projekt\n\nmein Wissen\n"))

    def test_claude_md_ohne_teile_wird_nicht_angefasst(self):
        inhalt = "# Eigene Regeln\n\nnichts mit Teilen\n"
        (self.repo / "CLAUDE.md").write_text(inhalt, encoding="utf-8")
        bericht = dict((p, s) for s, p in uebernehmen.uebernehmen(self.repo))
        self.assertEqual((self.repo / "CLAUDE.md").read_text(encoding="utf-8"), inhalt)
        self.assertTrue(bericht["CLAUDE.md"].startswith("übersprungen"))

    def test_pins_des_repos_bleiben(self):
        wf = self.repo / ".github" / "workflows" / "security-review.yml"
        wf.parent.mkdir(parents=True)
        pin = "a" * 40
        wf.write_text(f"# {uebernehmen.VERMERK}\nsteps:\n  - uses: actions/checkout@{pin} # v9.9.9\n",
                      encoding="utf-8")
        uebernehmen.uebernehmen(self.repo)
        neu = wf.read_text(encoding="utf-8")
        self.assertIn(f"actions/checkout@{pin} # v9.9.9", neu)
        self.assertIn("anthropics/claude-code-action@", neu)

    def test_pruefen_schreibt_nichts(self):
        rueckgabe = uebernehmen.main([str(self.repo), "--pruefen"])
        self.assertEqual(rueckgabe, 1)
        self.assertFalse((self.repo / "CLAUDE.md").exists())
        self.assertFalse((self.repo / ".claude").exists())

    def test_kein_git_repo_bricht_ab(self):
        with tempfile.TemporaryDirectory() as leer:
            with self.assertRaises(SystemExit):
                uebernehmen.uebernehmen(leer)

    def test_versionsname_statt_hash_wird_ersetzt(self):
        wf = self.repo / ".github" / "workflows" / "security-review.yml"
        wf.parent.mkdir(parents=True)
        wf.write_text(f"# {uebernehmen.VERMERK}\n  - uses: actions/checkout@main\n", encoding="utf-8")
        uebernehmen.uebernehmen(self.repo)
        neu = wf.read_text(encoding="utf-8")
        self.assertNotIn("actions/checkout@main", neu)
        self.assertRegex(neu, r"actions/checkout@[0-9a-f]{40}")

    def test_projekteigene_datei_bleibt_ohne_erzwingen(self):
        datei = self.repo / ".claude" / "agents" / "security-reviewer.md"
        datei.parent.mkdir(parents=True)
        datei.write_text("eigene Regeln: Zahlungsauslösung ist kritisch\n", encoding="utf-8")
        bericht = dict((p, s) for s, p in uebernehmen.uebernehmen(self.repo))
        self.assertIn("Zahlungsauslösung", datei.read_text(encoding="utf-8"))
        self.assertTrue(bericht[".claude/agents/security-reviewer.md"].startswith("übersprungen"))
        uebernehmen.uebernehmen(self.repo, erzwingen=True)
        self.assertIn(uebernehmen.VERMERK, datei.read_text(encoding="utf-8"))

    def test_verknuepfung_im_ziel_bricht_ab(self):
        with tempfile.TemporaryDirectory() as draussen:
            (self.repo / ".claude").symlink_to(draussen)
            with self.assertRaises(SystemExit):
                uebernehmen.uebernehmen(self.repo)
            self.assertEqual(list(pathlib.Path(draussen).iterdir()), [])

    def test_teil_a_nur_am_zeilenanfang(self):
        inhalt = "# K\n\nText mit ## Teil A mitten drin\n\n## Teil A\nalt\n## Teil B\nB\n"
        (self.repo / "CLAUDE.md").write_text(inhalt, encoding="utf-8")
        uebernehmen.uebernehmen(self.repo)
        claude = (self.repo / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertIn("Text mit ## Teil A mitten drin", claude)
        self.assertNotIn("\nalt\n", claude)


if __name__ == "__main__":
    unittest.main()
