# Agenten-Netzwerk

<!-- Aus joachim-png/.github/vorlage. Hier nicht ändern. -->

Neue Funktionen baut Claude Code mit einem festen Team aus spezialisierten Agenten.
Gestartet wird alles mit einem Befehl:

```
/neue-funktion <was die Funktion können soll>
```

Das Vorgehen ist in allen Projekten gleich. Es kommt aus der Vorlage in
`joachim-png/.github/vorlage`; was nur dieses Projekt betrifft, steht in `CLAUDE.md`
(Steckbrief) und `docs/SECURITY.md`.
Aktualisiert wird mit `python3 vorlage/uebernehmen.py <repo>` aus `joachim-png/.github`.

## Der Ablauf

| # | Schritt | Wer | Ergebnis |
|---|---|---|---|
| 0 | Größe einschätzen | Haupt-Sitzung | klein überspringt 1 und 2 |
| 1 | Interview und Anforderungen | `ux-experte` + Joe | `docs/anforderungen/<name>.md` mit AK und DS |
| ✋ | **Joe bestätigt die Anforderungen** | Joe | ohne Okay kein Code |
| 2 | Technischer Plan | `architekt` | Arbeitspakete, parallel ja/nein, ADR, Lizenzen, Verbindungen |
| 3 | Tests aus den Akzeptanzkriterien | `tester` | Tests, noch rot |
| 4 | Code | `entwickler` (einer oder mehrere parallel) | Tests werden grün |
| 5 | Prüfen, alle drei gleichzeitig | `tester`, `anforderungs-pruefer`, `security-reviewer` | drei Ampeln |
| ↩ | Bei Funden zurück zu 4 | – | höchstens 2 Runden, dann fragt Claude Joe |
| 6 | ADR, Lernnotiz, Pull Request | Haupt-Sitzung | PR auf `main` als Entwurf; „bereit“, wenn grün; dann Claude-Prüfung |
| ✋ | **Joe mergt** (nur PRs auf „bereit“ und überall grün) | Joe | – |

## Die Agenten

Alle liegen unter `.claude/agents/`.

- **ux-experte**: bereitet das Interview vor und schreibt prüfbare Anforderungen.
  Ideen, die dabei entstehen, kommen aufs Ideenboard statt in den aktuellen Bau.
- **architekt**: plant Module, Arbeitspakete und entscheidet, ob parallel gebaut
  werden kann. Eine Datei gehört immer nur einem Paket.
- **tester**: schreibt die Tests vor dem Code und prüft danach alles. Fasst den
  Programm-Code nie an.
- **entwickler**: setzt ein Arbeitspaket um. Ändert keine Tests.
- **anforderungs-pruefer**: Abnahme wie im Sprint Review. Jedes AK und DS einzeln.
- **security-reviewer**: Datenschutz und IT-Sicherheit, läuft zusätzlich bei jedem PR
  als GitHub Action.

## Prüfungen bei jedem Pull Request (GitHub)

| Prüfung | Datei |
|---|---|
| Tests (und wo eingerichtet: Abdeckung) | `.github/workflows/ci.yml` |
| Geheimnisse, Code-Analyse mit Datenschutz-Regeln, Python-Sicherheit, Abhängigkeiten, Kommentar-Wächter | `.github/workflows/security.yml` (zentral) |
| Claude als Sicherheits- und Datenschutzprüfer mit Ampel | `.github/workflows/security-review.yml`, braucht das Secret `CLAUDE_CODE_OAUTH_TOKEN` |

## Warum so

- **Wer baut, prüft nicht.** Tests und Abnahme kommen von eigenen Agenten.
- **Datenschutz von Anfang an.** Die DS-Anforderungen entstehen im Interview.
- **Parallel nur, wo es sicher ist.** Prüfen läuft immer gleichzeitig, weil die
  Prüfer nur lesen. Bauen nur, wenn die Pakete getrennte Dateien haben.
- **Feste Grenzen.** Höchstens 2 Korrekturrunden.
- **Joe behält die Kontrolle.** Zwei Haltepunkte: Anforderungen bestätigen, PR mergen.

Jeder Agent-Aufruf verbraucht Kontingent. Für kleine Fehlerbehebungen reicht Schritt 0
mit „klein“ oder eine normale Anfrage ohne `/neue-funktion`.
