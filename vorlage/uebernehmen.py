"""Überträgt die gemeinsamen Dateien aus dieser Vorlage in ein Projekt-Repo.

Aufruf:
    python3 uebernehmen.py /pfad/zum/repo            # Dateien übernehmen
    python3 uebernehmen.py /pfad/zum/repo --pruefen  # nur zeigen, was sich ändern würde
    python3 uebernehmen.py /pfad/zum/repo --erzwingen  # auch projekteigene Fassungen ersetzen

Was passiert:
- Alle Dateien unter `dateien/` werden ins Repo kopiert (gleicher Pfad).
- In Workflows bleiben die `uses:`-Zeilen des Repos erhalten, wenn dort derselbe Baustein mit
  einem vollständigen Commit-Hash steht (den hält Dependabot aktuell). Steht dort ein
  Versionsname wie `@v1` oder `@main`, gilt der Hash der Vorlage.
- Eine vorhandene Datei ohne den Vermerk „Aus joachim-png/.github/vorlage“ ist projekteigen und
  wird nur mit `--erzwingen` ersetzt. Vorher prüfen, ob dort Projektwissen steht.
- Verknüpfungen (Symlinks) im Ziel werden nie verfolgt: Das Skript bricht ab.
- In `CLAUDE.md` wird nur Teil A ersetzt (von „## Teil A“ bis vor „## Teil B“). Teil B bleibt.
  Fehlt `CLAUDE.md`, entsteht eine neue mit Teil A und der leeren Vorlage für Teil B.

Nur Python-Standardbibliothek. Ändert nichts außerhalb der genannten Dateien und committet nicht.
"""

import argparse
import pathlib
import re
import sys

VORLAGE = pathlib.Path(__file__).resolve().parent
DATEIEN = VORLAGE / "dateien"
TEIL_A = VORLAGE / "CLAUDE-teil-a.md"
TEIL_B = VORLAGE / "CLAUDE-teil-b.md"

KOPF_CLAUDE = (
    "# Arbeitsregeln für dieses Repo\n\n"
    "Lies vor Änderungen `README.md`, `docs/ARCHITECTURE.md`, `docs/SECURITY.md` und "
    "`docs/DECISIONS.md`.\n\n"
)
USES = re.compile(r"^(\s*(?:-\s*)?uses:\s*)([^@\s]+)@(\S+)(.*)$")
HASH = re.compile(r"[0-9a-f]{40}")
VERMERK = "Aus joachim-png/.github/vorlage"


def vorlagen_dateien():
    """Alle Dateien der Vorlage als relative Pfade, sortiert. Verknüpfungen sind verboten."""
    dateien = []
    for p in DATEIEN.rglob("*"):
        if p.is_symlink():
            raise SystemExit(f"Verknüpfung in der Vorlage nicht erlaubt: {p.relative_to(DATEIEN)}")
        if p.is_file():
            dateien.append(p.relative_to(DATEIEN))
    return sorted(dateien)


def sicherer_pfad(ziel, rel):
    """Gibt ziel/rel zurück, wenn unterwegs keine Verknüpfung liegt und der Pfad im Ziel bleibt."""
    pfad = ziel
    for teil in pathlib.PurePosixPath(rel).parts:
        pfad = pfad / teil
        if pfad.is_symlink():
            raise SystemExit(f"Unsicherer Pfad, Verknüpfung gefunden: {rel}")
    if not pfad.resolve().is_relative_to(ziel):
        raise SystemExit(f"Pfad verlässt das Repo: {rel}")
    return pfad


def pins_behalten(neu, alt):
    """Ersetzt in `neu` die uses-Zeilen durch die des Repos, wenn dort derselbe Baustein steht."""
    pins = {}
    for zeile in alt.splitlines():
        treffer = USES.match(zeile)
        if treffer and HASH.fullmatch(treffer.group(3)):
            pins.setdefault(treffer.group(2), (treffer.group(3), treffer.group(4)))
    ergebnis = []
    for zeile in neu.splitlines(keepends=True):
        treffer = USES.match(zeile.rstrip("\n"))
        if treffer and treffer.group(2) in pins:
            ref, rest = pins[treffer.group(2)]
            ende = "\n" if zeile.endswith("\n") else ""
            zeile = f"{treffer.group(1)}{treffer.group(2)}@{ref}{rest}{ende}"
        ergebnis.append(zeile)
    return "".join(ergebnis)


def claude_md_neu(alt):
    """Gibt den neuen Inhalt von CLAUDE.md zurück oder None, wenn Teil A/B fehlen."""
    teil_a = TEIL_A.read_text(encoding="utf-8")
    if alt is None:
        return KOPF_CLAUDE + teil_a + TEIL_B.read_text(encoding="utf-8")
    a = re.search(r"^## Teil A\b", alt, re.M)
    b = re.search(r"^## Teil B\b", alt, re.M)
    if not a or not b or b.start() < a.start():
        return None
    return alt[:a.start()] + teil_a + alt[b.start():]


def uebernehmen(ziel, nur_pruefen=False, erzwingen=False):
    """Überträgt die Vorlage. Gibt eine Liste (Status, Pfad) zurück."""
    ziel = pathlib.Path(ziel).resolve()
    if not (ziel / ".git").exists():
        raise SystemExit(f"Kein Git-Repo: {ziel}")
    bericht = []

    for rel in vorlagen_dateien():
        quelle = DATEIEN / rel
        zieldatei = sicherer_pfad(ziel, rel)
        neu = quelle.read_text(encoding="utf-8")
        alt = zieldatei.read_text(encoding="utf-8") if zieldatei.exists() else None
        if alt is not None and VERMERK not in alt and not erzwingen:
            bericht.append(("übersprungen (projekteigen)", str(rel)))
            continue
        if alt is not None and rel.parts[:2] == (".github", "workflows"):
            neu = pins_behalten(neu, alt)
        if alt == neu:
            bericht.append(("gleich", str(rel)))
            continue
        bericht.append(("neu" if alt is None else "geändert", str(rel)))
        if not nur_pruefen:
            zieldatei.parent.mkdir(parents=True, exist_ok=True)
            zieldatei.write_text(neu, encoding="utf-8")

    claude = sicherer_pfad(ziel, "CLAUDE.md")
    alt = claude.read_text(encoding="utf-8") if claude.exists() else None
    neu = claude_md_neu(alt)
    if neu is None:
        bericht.append(("übersprungen (kein Teil A/B)", "CLAUDE.md"))
    elif neu == alt:
        bericht.append(("gleich", "CLAUDE.md"))
    else:
        bericht.append(("neu" if alt is None else "geändert", "CLAUDE.md"))
        if not nur_pruefen:
            claude.write_text(neu, encoding="utf-8")
    return bericht


def main(argumente=None):
    parser = argparse.ArgumentParser(description="Gemeinsame Dateien aus der Vorlage übernehmen.")
    parser.add_argument("ziel", help="Pfad zum Projekt-Repo")
    parser.add_argument("--pruefen", action="store_true", help="nur anzeigen, nichts schreiben")
    parser.add_argument("--erzwingen", action="store_true", help="auch projekteigene Dateien ersetzen")
    args = parser.parse_args(argumente)
    bericht = uebernehmen(args.ziel, nur_pruefen=args.pruefen, erzwingen=args.erzwingen)
    for status, pfad in bericht:
        print(f"{status:<30} {pfad}")
    veraendert = [b for b in bericht if b[0] in ("neu", "geändert")]
    print(f"\n{len(veraendert)} Datei(en) {'würden geändert' if args.pruefen else 'geändert'}.")
    return 1 if (args.pruefen and veraendert) else 0


if __name__ == "__main__":
    sys.exit(main())
