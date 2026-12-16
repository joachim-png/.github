# Arbeitsregeln für dieses Repo

<!-- Vorgehen aus joachim-png/.github/vorlage. Teil A gilt für alle Projekte und wird
     zentral gepflegt. Teil B (Steckbrief, Projektregeln) gehört nur diesem Repo. -->

Lies vor Änderungen `README.md`, `docs/ARCHITECTURE.md`, `docs/SECURITY.md` und `docs/DECISIONS.md`.

## Teil A – gilt in allen Projekten

### Unverhandelbar
- Keine echten privaten Daten und keine Zugangsdaten im Repo, auch nicht in Tests.
  Testdaten werden erfunden oder kommen aus dem Testdaten-Generator (siehe Steckbrief).
- Geheimnisse nie in Code, Logs, Commits oder Kommentaren. Wo sie liegen, steht in `docs/SECURITY.md`.
- Die privaten Dateien aus dem Steckbrief nie lesen, auch nicht per Shell. Bei Fehlern nach der
  Fehlermeldung fragen. Technische Sperre: `.claude/settings.json`.
- Logs nur mit Anzahl, Zeit, Status. Keine privaten Inhalte.
- Verbindungen nach außen nur, wenn sie in `docs/SECURITY.md` stehen.
- Neue Abhängigkeit → vorher Lizenz prüfen und in `THIRD_PARTY_LICENSES.md` eintragen.
  GPL/AGPL ausgeschlossen, LGPL nur unverändert. Die freie Edition ist der Standard.

### Arbeitsweise
- Jede Änderung über einen eigenen Pull Request auf `main`. Baut etwas auf einem offenen PR auf:
  vorher Joe fragen. Joe mergt, nie Claude.
- Vor „fertig“: Tests laufen lassen, PR-Status und Prüfungen ansehen, prüfen, dass der Commit
  wirklich im PR angekommen ist. Ehrlich sagen, was getestet ist und was nicht.
- Kommentare nur ans Zeilenende hängen, nie mitten in eine Zeile einfügen.
- Scheitern zwei Versuche: aufhören, Ursache suchen, anderen Weg vorschlagen.

### Neue Funktionen
- Laufen über das Agenten-Netzwerk: `/neue-funktion <Beschreibung>`. Ablauf: `docs/AGENTEN.md`.
- Anforderungen mit Akzeptanzkriterien (AK-n) und Datenschutz-Anforderungen (DS-n) liegen in
  `docs/anforderungen/`.

### Entscheidungen und Lernen
- Jede Architekturentscheidung bekommt einen ADR-Eintrag in `docs/DECISIONS.md`.
- Nach jeder Funktion eine Lernnotiz unter `docs/lernnotizen/`.

### Sprache
- Dokumentation, Issues, Commits und Texte für Joe auf Deutsch, in einfacher Sprache.

## Teil B – dieses Projekt

### Steckbrief

| | |
|---|---|
| Zweck | ANPASSEN |
| Läuft auf | ANPASSEN (Gerät, Start) |
| Oberfläche / Ausgabe | ANPASSEN |
| Sprache im Code | ANPASSEN (z. B. Bezeichner Englisch, Kommentare Deutsch) |
| Tests | `ANPASSEN` |
| Stil-Prüfung | `ANPASSEN` oder „keine“ |
| Testdaten | ANPASSEN |
| Private Dateien (nie lesen) | ANPASSEN |

### Projektregeln
- ANPASSEN
