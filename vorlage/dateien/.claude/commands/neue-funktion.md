---
description: "Neue Funktion mit dem Agenten-Netzwerk bauen – Interview, Plan, Tests, Code, Prüfung, Pull Request"
argument-hint: "<kurze Beschreibung der Funktion>"
---

<!-- Aus joachim-png/.github/vorlage. Hier nicht ändern: Projektwissen gehört in CLAUDE.md. -->

Baue mit dem Agenten-Netzwerk diese Funktion:

$ARGUMENTS

Du bist der Orchestrator. Du rufst die Agenten unter `.claude/agents/` auf, reichst
Ergebnisse weiter und hältst Joe auf dem Laufenden. Joe ist Programmieranfänger:
einfaches Deutsch, Ergebnis zuerst, kurze Zwischenstände. Alle Regeln aus `CLAUDE.md`
gelten in jedem Schritt; Testbefehl und Stil-Prüfung stehen dort im Steckbrief.

## Schritt 0 – Größe einschätzen

- **klein**: Fehlerbehebung oder Änderung an einer Stelle → Schritt 1 und 2 entfallen.
  Schreib 1–3 Akzeptanzkriterien selbst in die PR-Beschreibung und lass Joe sie kurz
  bestätigen.
- **mittel / groß**: alle Schritte.

Sag Joe in einem Satz, wie du einordnest. Er kann widersprechen.

Lege einen Branch von aktuellem `main` an: `feature/<kurzname>`. Baut die Funktion auf
einem offenen PR auf, frag Joe vorher.

## Schritt 1 – Anforderungen (Agent `ux-experte`)

1. `ux-experte` mit Auftrag A aufrufen: Interviewfragen vorbereiten.
2. Die Fragen Joe stellen, gebündelt, mit den Antwortmöglichkeiten des Agenten.
   Ergänzende Ideen zeigst du getrennt mit der Frage, ob sie aufs Ideenboard sollen.
   Sie werden nicht mitgebaut.
3. `ux-experte` mit Auftrag B und Joes Antworten aufrufen: Er schreibt
   `docs/anforderungen/<kurzname>.md`.

## ✋ Haltepunkt 1 – Joe bestätigt

Zeig Joe AK, DS und „Nicht im Umfang“ kurz zusammengefasst. **Warte auf sein Okay.**
Ändert er etwas, passe die Datei an. Ohne Bestätigung kein Code.

## Schritt 2 – Technischer Plan (Agent `architekt`)

`architekt` mit der Anforderungsdatei aufrufen. Zeig Joe die Kurzfassung: Pakete,
parallel ja/nein, ADR ja/nein, neue Bibliotheken ja/nein, neue Verbindungen nach außen
ja/nein. Braucht der Plan eine neue Bibliothek, eine neue Verbindung nach außen oder
widerspricht er einer Anforderung, frag Joe, bevor es weitergeht. Sonst weiter.

## Schritt 3 – Tests zuerst (Agent `tester`, Auftrag A)

`tester` schreibt die Tests aus AK und DS. Sie dürfen noch rot sein, müssen aber laden.

## Schritt 4 – Code (Agent `entwickler`)

- Ein Arbeitspaket → ein `entwickler`.
- Mehrere Pakete und der Plan erlaubt Parallelität → je Paket ein `entwickler`,
  **gleichzeitig** gestartet.
- Sonst Pakete nacheinander.

Prüf danach mit `git status`, dass nur geplante Dateien geändert wurden.

## Schritt 5 – Prüfen (drei Agenten gleichzeitig)

Starte diese drei **parallel**, sie lesen nur:
- `tester` mit Auftrag B
- `anforderungs-pruefer` mit der Anforderungsdatei
- `security-reviewer`, mit dem Hinweis auf die Anforderungsdatei und ihre DS-Punkte

## ↩ Korrekturschleife – höchstens 2 Runden

Ist eine Ampel 🔴 oder gibt es 🟡-Funde, die vor dem Merge geklärt werden sollten:
Funde sammeln, `entwickler` mit genau diesen Funden aufrufen, dann Schritt 5 wiederholen.

**Nach 2 Runden nicht grün: aufhören.** Erklär Joe, was offen ist, was du als Ursache
vermutest (als Vermutung gekennzeichnet) und welchen anderen Weg du vorschlägst.

## Schritt 6 – Abschluss

1. ADR, falls vorgesehen, in `docs/DECISIONS.md`. Nummer erst jetzt festlegen: vorher
   `main` in den Branch holen und die höchste vorhandene Nummer prüfen.
2. Lernnotiz als **neue Datei** `docs/lernnotizen/JJJJ-MM-TT-kurzer-titel.md`
   (`## Tag <Nr> · <Datum> · <Titel>`): was gebaut wurde und 2–3 Dinge zum Lernen.
   Im Inhaltsverzeichnis `docs/lernnotizen/README.md` genau eine Zeile am Ende anfügen.
3. Commit auf Deutsch, Branch pushen, **Pull Request auf `main` als Entwurf**. Beschreibung: Link zur
   Anforderungsdatei, AK-Tabelle aus der Abnahme, Ampeln der drei Prüfer, „manuell
   prüfen“ für Joe.
4. Prüf, dass der Commit im PR angekommen ist, und warte Tests und zentralen
   Sicherheits-Check ab. Erst wenn beide grün sind und nichts mehr nachkommt: PR auf
   „bereit“ schalten. Dann läuft die Claude-Prüfung (sie überspringt Entwürfe).
5. Meldet die Claude-Prüfung Funde: PR zurück auf Entwurf, beheben, wieder auf „bereit“.
   Fertig meldest du erst, wenn alle Prüfungen grün sind.

## ✋ Haltepunkt 2 – Joe mergt

Du mergst nie selbst. Sag Joe zum Schluss:
- was gebaut wurde (2–3 Sätze)
- was getestet wurde und was nicht
- was er selbst ansehen oder ausprobieren soll
- den PR-Link
