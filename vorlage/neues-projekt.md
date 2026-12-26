# Neues Projekt anlegen

Reihenfolge: erst der Produkt-Steckbrief, dann das Repo. So muss später nichts umgebaut werden,
weil sich herausstellt, dass es doch für andere Menschen oder andere Geräte gedacht ist.

## 1. Produkt-Steckbrief (4 Fragen an Joe, als Klick-Auswahl, eine nach der anderen)

| Frage | Typische Antworten | Was davon abhängt |
|---|---|---|
| **Für wen?** | nur Joe · Familie · Laien/Kunden · Technik-Interessierte | Bedienung (Terminal oder Maske), Texte, Fehlermeldungen |
| **Welche Geräte?** | Mac · Mac und Windows · iPhone · Heimserver/Docker · Browser | Passwortspeicher, Autostart, Tests in der CI, Installationspaket |
| **Privat oder Produkt?** | nur privat · erst privat, später Produkt (Curious Fox) · Produkt von Anfang an | Lizenzen, Datenschutzhinweis, Signatur, Prüfpflichten von Anbietern |
| **Budget?** | nur kostenlos · kleine laufende Kosten ok · Budget vorhanden | freie oder bezahlte Dienste, Mac-Läufe in der CI, Apple-/Microsoft-Entwicklerkonto |

Die Antworten kommen in Teil B von `CLAUDE.md` (Zeilen „Zielgruppe“, „Geräte“, „Ziel“, „Budget“)
und als ADR-001/002 in `docs/DECISIONS.md`.

## 2. Repo anlegen (Joe)

1. github.com/new: Name, **Private**, ohne README, ohne .gitignore, ohne Lizenz.
2. **Settings → Secrets and variables → Actions:** `CLAUDE_CODE_OAUTH_TOKEN` (Wert aus Vaultwarden
   oder neu mit `claude setup-token`).
3. **Settings → Secrets and variables → Dependabot:** dasselbe Secret noch einmal, sonst ist die
   Claude-Prüfung bei Dependabot-PRs rot.
4. **github.com/settings/installations → Claude → Configure:** Zugriff auf das neue Repo, falls
   dort nicht „All repositories“ steht.

## 3. Grundgerüst (Claude)

1. Startcommit nur mit kurzer `README.md` direkt auf `main` (einmalige Ausnahme, damit ein PR ein
   Ziel hat).
2. Branch `chore/grundgeruest`, dann:
   `python3 /pfad/zu/.github/vorlage/uebernehmen.py /pfad/zum/repo`
3. Projektdateien anlegen: `CLAUDE.md` Teil B (Vorlage `CLAUDE-teil-b.md`), `docs/ARCHITECTURE.md`,
   `docs/SECURITY.md`, `docs/DECISIONS.md`, `THIRD_PARTY_LICENSES.md`, `.claude/settings.json`,
   `.gitignore`, `.github/workflows/ci.yml`, `.github/dependabot.yml`, Lernnotiz Tag 1.
4. Lokal prüfen (Tests, security-reviewer), PR als Entwurf, auf „bereit“, wenn grün.
5. Beim allerersten PR läuft die Claude-Prüfung nicht: Der Workflow muss erst auf `main` liegen.
   Stellvertretend prüft der lokale security-reviewer, das Ergebnis steht in der PR-Beschreibung.
