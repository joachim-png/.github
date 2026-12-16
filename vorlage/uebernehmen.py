#!/usr/bin/env python3
"""Überträgt das gemeinsame Vorgehen (Banking-App-Vorgehen) in ein Projekt-Repo.

    python3 uebernehmen.py <pfad-zum-repo>            # zeigt nur, was passieren würde
    python3 uebernehmen.py <pfad-zum-repo> --schreiben

Zwei Arten von Dateien:
- ALLGEMEIN: gilt für alle Projekte, wird immer auf den Stand der Vorlage gebracht.
- PROJEKT: wird nur angelegt, wenn sie fehlt. Danach gehört sie dem Projekt.
- CLAUDE.md: Teil A (für alle) kommt aus der Vorlage, Teil B (Projekt) bleibt erhalten.

Nur Python-Standardbibliothek.
"""

import argparse
import sys
from pathlib import Path

VORLAGE = Path(__file__).resolve().parent

ALLGEMEIN = [
    ".claude/agents/ux-experte.md",
    ".claude/agents/architekt.md",
    ".claude/agents/tester.md",
    ".claude/agents/entwickler.md",
    ".claude/agents/anforderungs-pruefer.md",
    ".claude/agents/security-reviewer.md",
    ".claude/commands/neue-funktion.md",
    "docs/AGENTEN.md",
    "docs/anforderungen/VORLAGE.md",
    ".github/workflows/security.yml",
    ".github/workflows/security-review.yml",
]

PROJEKT = [
    "docs/ARCHITECTURE.md",
    "docs/SECURITY.md",
    "docs/DECISIONS.md",
    "docs/lernnotizen/README.md",
    "THIRD_PARTY_LICENSES.md",
    ".claude/settings.json",
]

TEIL_B = "## Teil B – dieses Projekt"


def neue_claude_md(vorlage_text, alt_text):
    """Teil A aus der Vorlage, Teil B aus dem Projekt (falls vorhanden)."""
    teil_a = vorlage_text.split(TEIL_B)[0]
    if alt_text is not None and TEIL_B in alt_text:
        return teil_a + TEIL_B + alt_text.split(TEIL_B, 1)[1]
    if alt_text is not None:
        # Alte CLAUDE.md ohne Teil-Struktur: Inhalt als Projektregeln behalten, nichts verlieren.
        return (vorlage_text.rstrip("\n") + "\n\n### Bisherige Arbeitsregeln (übernommen)\n\n"
                + alt_text.strip() + "\n")
    return vorlage_text


def plane(ziel):
    """Liefert Liste von (pfad, aktion, neuer_inhalt). Aktion: neu, aktualisieren, gleich, behalten."""
    schritte = []
    for rel in ALLGEMEIN:
        neu = (VORLAGE / rel).read_text(encoding="utf-8")
        datei = ziel / rel
        if not datei.exists():
            schritte.append((rel, "neu", neu))
        elif datei.read_text(encoding="utf-8") != neu:
            schritte.append((rel, "aktualisieren", neu))
        else:
            schritte.append((rel, "gleich", None))
    for rel in PROJEKT:
        datei = ziel / rel
        if datei.exists():
            schritte.append((rel, "behalten", None))
        else:
            schritte.append((rel, "neu", (VORLAGE / rel).read_text(encoding="utf-8")))
    vorlage_md = (VORLAGE / "CLAUDE.md").read_text(encoding="utf-8")
    alt = (ziel / "CLAUDE.md").read_text(encoding="utf-8") if (ziel / "CLAUDE.md").exists() else None
    neu_md = neue_claude_md(vorlage_md, alt)
    aktion = "neu" if alt is None else ("gleich" if neu_md == alt else "aktualisieren")
    schritte.append(("CLAUDE.md", aktion, neu_md if aktion != "gleich" else None))
    return schritte


def main(argv=None):
    ap = argparse.ArgumentParser(description="Gemeinsames Vorgehen in ein Repo übertragen")
    ap.add_argument("repo", help="Pfad zum Projekt-Repo")
    ap.add_argument("--schreiben", action="store_true", help="wirklich schreiben")
    args = ap.parse_args(argv)

    ziel = Path(args.repo).expanduser().resolve()
    if not (ziel / ".git").exists():
        print(f"{ziel} ist kein Git-Repo. Abbruch.")
        return 1

    schritte = plane(ziel)
    for rel, aktion, inhalt in schritte:
        print(f"{aktion:14} {rel}")
        if args.schreiben and inhalt is not None:
            datei = ziel / rel
            datei.parent.mkdir(parents=True, exist_ok=True)
            datei.write_text(inhalt, encoding="utf-8")
    offen = [rel for rel, _, _ in schritte
             if (ziel / rel).exists() and "ANPASSEN" in (ziel / rel).read_text(encoding="utf-8")]
    if not args.schreiben:
        print("\nNur Vorschau. Mit --schreiben wirklich übernehmen.")
    elif offen:
        print("\nNoch anzupassen (enthält ANPASSEN): " + ", ".join(offen))
    return 0


if __name__ == "__main__":
    sys.exit(main())
