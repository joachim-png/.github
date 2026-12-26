# Vorlage für alle Projekte

Hier liegt alles, was in Joes Projekten gleich ist. Gepflegt wird es **nur hier**. In die
Projekte kommt es mit einem Befehl, so wirkt ein Fix überall.

| Datei | Inhalt |
|---|---|
| `dateien/` | wird 1:1 in jedes Repo kopiert: Agenten, `/neue-funktion`, `docs/AGENTEN.md`, Anforderungsvorlage, Sicherheits-Workflows |
| `CLAUDE-teil-a.md` | Regeln für alle Projekte, ersetzt Teil A in `CLAUDE.md` |
| `CLAUDE-teil-b.md` | leere Vorlage für den projekteigenen Teil B |
| `neues-projekt.md` | Produkt-Steckbrief (4 Fragen) und Schritte für ein neues Repo |
| `uebernehmen.py` | überträgt die Vorlage in ein Repo |

## Benutzen

```bash
python3 vorlage/uebernehmen.py /pfad/zum/repo --pruefen
python3 vorlage/uebernehmen.py /pfad/zum/repo
```

- Der erste Befehl zeigt nur, welche Dateien sich ändern würden, und schreibt nichts.
- Der zweite überträgt die Dateien. Danach wie immer: Branch, Tests, PR als Entwurf.

Das Skript ändert nur die Dateien der Vorlage und Teil A von `CLAUDE.md`. Es committet nicht.
Commit-Hashes in den Workflows des Repos bleiben stehen, die hält dort Dependabot aktuell.

## Tests

```bash
python3 -m unittest vorlage/test_uebernehmen.py -v
```
