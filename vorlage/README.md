# Vorlage: gemeinsames Vorgehen für alle IT-Projekte

Das Vorgehen der Banking-App, verallgemeinert für alle Projekte: Agenten-Netzwerk mit
`/neue-funktion`, Anforderungen mit AK/DS, ADRs, Lernnotizen, Pull Requests mit
zentralem Sicherheits-Check und Claude-Prüfung.

## Was allgemein ist und was dem Projekt gehört

| Datei | Art | Beim Aktualisieren |
|---|---|---|
| `.claude/agents/*.md` (6 Agenten) | allgemein | wird überschrieben |
| `.claude/commands/neue-funktion.md` | allgemein | wird überschrieben |
| `docs/AGENTEN.md`, `docs/anforderungen/VORLAGE.md` | allgemein | wird überschrieben |
| `.github/workflows/security.yml`, `security-review.yml` | allgemein | wird überschrieben |
| `CLAUDE.md` | gemischt | Teil A aus der Vorlage, Teil B (Steckbrief, Projektregeln) bleibt |
| `docs/ARCHITECTURE.md`, `docs/SECURITY.md`, `docs/DECISIONS.md` | Projekt | nur angelegt, wenn sie fehlen |
| `docs/lernnotizen/README.md`, `THIRD_PARTY_LICENSES.md`, `.claude/settings.json` | Projekt | nur angelegt, wenn sie fehlen |

Die Agenten kennen kein Projekt. Was sie über ein Projekt wissen müssen, lesen sie aus
dem **Steckbrief** in `CLAUDE.md` (Testbefehl, Testdaten, private Dateien) und aus
`docs/SECURITY.md` (private Daten, erlaubte Verbindungen nach außen).

Nicht in der Vorlage, weil projektabhängig: `.github/workflows/ci.yml` (Tests).

## In ein Projekt übernehmen oder aktualisieren

```bash
python3 vorlage/uebernehmen.py ~/Developer/<projekt>
python3 vorlage/uebernehmen.py ~/Developer/<projekt> --schreiben
```

Der erste Aufruf zeigt nur, was passieren würde. Danach alle Stellen mit `ANPASSEN`
füllen, das Secret `CLAUDE_CODE_OAUTH_TOKEN` im Repo hinterlegen (Token aus
`claude setup-token`) und alles als Pull Request einreichen.

## Vorgehen ändern

Änderungen am Vorgehen nur hier, per Pull Request. Danach in jedem Projekt
`uebernehmen.py --schreiben` laufen lassen und als PR einreichen.
