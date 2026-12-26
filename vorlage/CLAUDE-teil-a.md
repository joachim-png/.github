## Teil A – gilt in allen Projekten

<!-- Aus joachim-png/.github/vorlage (CLAUDE-teil-a.md). Hier nicht ändern: uebernehmen.py
     überschreibt diesen Teil. Projektwissen gehört in Teil B. -->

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
- GitHub-Bausteine in Workflows nur mit Commit-Hash (`uses: name@<hash> # vX.Y.Z`), nie mit
  Versionsnamen oder `@main`. `.github/dependabot.yml` hält sie und die Pakete wöchentlich aktuell.

### Arbeitsweise
- Jede Änderung über einen eigenen Pull Request auf `main`. Baut etwas auf einem offenen PR auf:
  vorher Joe fragen. Joe mergt, nie Claude.
- **Erst prüfen, dann hochladen:** Vor jedem Push mit Änderungen an Code, Workflows,
  Sicherheitsregeln oder Doku laufen lokal die Tests und der Agent `security-reviewer`.
  KRITISCH wird immer vor dem Push behoben. HOCH und MITTEL werden behoben oder Joe vorgelegt.
- **PRs zuerst als Entwurf:** Jeder PR wird als Entwurf geöffnet. Auf „bereit“ wird er erst
  geschaltet, wenn Tests und Sicherheits-Check grün sind und nichts mehr nachkommt. Danach läuft
  die Claude-Prüfung. Meldet sie Funde, geht der PR zurück auf Entwurf. **Joe mergt nur PRs, die
  auf „bereit“ stehen und überall grün sind.** Grün heißt: Die Claude-Prüfung zum letzten Commit
  ist wirklich gelaufen (nicht übersprungen) und meldet FREIGEGEBEN. Bei VORBEHALT bleibt der Haken
  grün (nur Warnung), es zählt aber die Ampel im PR-Kommentar: Claude nennt die offenen Punkte, und
  Joe mergt nur, wenn er sie bewusst annimmt.
- Einzige Ausnahme von „überall grün“: PRs, die die Claude-Prüfung selbst ändern
  (`security-review.yml`, auch Dependabot-Updates daran). Dort kann sie nicht laufen. Dann lässt
  Claude vor dem Merge den lokalen `security-reviewer` laufen und schreibt das Ergebnis in den PR.
- Vor „fertig“: Tests laufen lassen, PR-Status und Prüfungen ansehen, prüfen, dass der Commit
  wirklich im PR angekommen ist. Ehrlich sagen, was getestet ist und was nicht.
- Kommentare nur ans Zeilenende hängen, nie mitten in eine Zeile einfügen.
- Scheitern zwei Versuche: aufhören, Ursache suchen, anderen Weg vorschlagen.

### Neue Funktionen
- Laufen über das Agenten-Netzwerk: `/neue-funktion <Beschreibung>`. Ablauf: `docs/AGENTEN.md`.
- Anforderungen mit Akzeptanzkriterien (AK-n) und Datenschutz-Anforderungen (DS-n) liegen in
  `docs/anforderungen/`.

### Neue Projekte
- Vor dem ersten Commit beantwortet Joe den Produkt-Steckbrief (für wen, welche Geräte, privat
  oder Produkt, Budget), siehe `joachim-png/.github/vorlage/neues-projekt.md`. Die Antworten
  stehen in Teil B.

### Entscheidungen und Lernen
- Jede Architekturentscheidung bekommt einen ADR-Eintrag in `docs/DECISIONS.md`.
- Nach jeder Funktion eine Lernnotiz unter `docs/lernnotizen/`.

### Sprache
- Dokumentation, Issues, Commits und Texte für Joe auf Deutsch, in einfacher Sprache.

