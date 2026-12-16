# Entscheidungslog

Jede Architektur- oder Projektentscheidung bekommt einen Eintrag: Kontext, Entscheidung, Folgen.
Einträge werden nicht gelöscht, nur durch neuere ersetzt (Status „abgelöst durch ADR-n“).

---

## ADR-001: Vorgehen wie in der Banking-App

**Datum:** JJJJ-MM-TT · **Status:** gültig

**Kontext:** Joe möchte in allen IT-Projekten dasselbe Vorgehen nutzen.

**Entscheidung:** Das Projekt nutzt die Vorlage aus `joachim-png/.github/vorlage`:
Agenten-Netzwerk mit `/neue-funktion`, Anforderungen mit AK/DS, ADRs, Lernnotizen,
Pull Requests mit zentralem Sicherheits-Check und Claude-Prüfung.

**Folgen:** Allgemeine Teile werden zentral gepflegt und mit `uebernehmen.py` aktualisiert.
Projektwissen steht in `CLAUDE.md` (Teil B), `docs/ARCHITECTURE.md` und `docs/SECURITY.md`.
