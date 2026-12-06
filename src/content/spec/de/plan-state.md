---
title: Plan-Zustand
description: "Die v5-Zustandsschicht für Pläne (manifest.json, state.json und Gate-Einträge) sowie die journalbasierten Snapshots mit eigenen Schemas für v6, v7 und v8."
order: 8
lang: de
section: State
---

# Plan-Zustand

> **Versionsumfang:** Diese Seite spezifiziert die **v5-Zustandsschicht**, die v5-Pläne während ihrer gesamten Lebensdauer behalten. Pläne, die mit dem aktuellen Paket (DWP 8.0.0, Release `v8.0.0`) erstellt werden, verwenden stattdessen die [Aufzeichnungsschicht](/spec/record-layer). In v6- und v7-Plänen ist der Ergebnisvertrag (`contract.json`) maßgeblich, das nur anhängbare Journal (`journal.ndjson`) die Quelle der Wahrheit und `state.json` ein abgeleiteter Snapshot gemäß `plan-snapshot/v6`. In v8-Plänen entspricht es `plan-snapshot/v8`. Das Ledger erzeugt es mit `ledger.py project` neu; es DARF NICHT manuell bearbeitet werden.

## Welche Zustandsschicht gilt

| Plan-Generation | Quelle der Wahrheit | `state.json` | Schemas |
| --- | --- | --- | --- |
| v5 (und ältere v1/v2-Pläne) | der Markdown-Plan, mit dieser JSON-Schicht als Projektion | vom Agenten an den unten genannten Protokollpunkten geschrieben | [`plan-manifest/v5`](https://deepworkplan.com/schema/plan-manifest/v5.json), [`plan-state/v5`](https://deepworkplan.com/schema/plan-state/v5.json) (v1 und v2 bleiben für ältere Pläne gültig) |
| v6 und v7 | der Vertrag plus das nur anhängbare Journal | ein aus dem Journal projizierter Snapshot, nie manuell geschrieben |  [`plan-manifest/v7`](https://deepworkplan.com/schema/plan-manifest/v7.json), [`plan-contract/v7`](https://deepworkplan.com/schema/plan-contract/v7.json), [`journal-event/v7`](https://deepworkplan.com/schema/journal-event/v7.json) (oder ihre v6-Entsprechungen) |
| v8 | der Vertrag plus das nur anhängbare Journal | ein aus dem Journal projizierter Snapshot, nie manuell geschrieben |  [`plan-manifest/v7`](https://deepworkplan.com/schema/plan-manifest/v7.json), [`plan-contract/v8`](https://deepworkplan.com/schema/plan-contract/v8.json), [`journal-event/v8`](https://deepworkplan.com/schema/journal-event/v8.json), [`plan-snapshot/v8`](https://deepworkplan.com/schema/plan-snapshot/v8.json) |

v8-Pläne verwenden `plan-manifest/v7` mit `plan-contract/v8`, `journal-event/v8` und `plan-snapshot/v8`; v7-Manifest- und Journal-Event-Schemas bleiben für bestehende Pläne unterstützt.
Ein Plan wechselt nie implizit die Generation: v5-Pläne behalten diese Regeln, und der Wechsel eines Plans zu v6 ist eine ausdrückliche Migration mit Vorschau ([Aufzeichnungsschicht](/spec/record-layer#coexistence-and-migration)). Kanonische Quellen: [V6_LIFECYCLE.md](https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.1.3/skills/deepworkplan/spec/V6_LIFECYCLE.md) · [V7_CONTRACT.md](https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.1.3/skills/deepworkplan/spec/V7_CONTRACT.md).

**Version 5.0.0. Status: Stabil.** Dieses Dokument spezifiziert die maschinenlesbare Plan-Zustandsschicht der Deep Work Plan Methodik, nun an die eigene Version des DWP-Standards angeglichen — keine bestehende Anforderung wird durch die Neunummerierung abgeschwächt. Diese Revision dokumentiert außerdem den abgesicherten Zustands-Updater, die verifizierte Plan-Veröffentlichung und die Nachweis-Wahrheitsregeln, die ein abgeschlossener Plan erfüllen muss (siehe unten). Die Schlüsselwörter MUSS, DARF NICHT, SOLLTE, SOLLTE NICHT und KANN sind so zu interpretieren, wie in RFC 2119 beschrieben.

Zwei JSON-Artefakte — `manifest.json` (die statische Identität des Plans) und `state.json` (der lebendige, aufgabenbezogene Ausführungszustand einschließlich Validierungs-Gate-Ergebnisse) — die jeder Plan gemeinsam mit seinen Markdown-Dateien führen KANN, und die unbeaufsichtigte Ausführung (siehe [Agentenprotokoll](/spec/agent-protocol#execution-profiles)) und Nicht-git-Arbeitsbereiche (siehe [Archetypen](/spec/archetypes) §3) führen MÜSSEN.

Der Markdown-Plan bleibt die **menschenlesbare Quelle der Wahrheit**. Die JSON-Schicht ist eine **abgeleitete Projektion**: Sie wird vom Agenten zu definierten Protokollpunkten neu erzeugt, niemals manuell bearbeitet und darf der Markdown-Quelle niemals stillschweigend widersprechen. Ihr Zweck ist Interoperabilität — Linting, Konformitätsprüfung, Diffing, Dashboards, Registry-Entdeckung und Synchronisation mit externer Sitzungsinfrastruktur — alles Dinge, die auf Prosa nicht zuverlässig aufgebaut werden können.

## Warum diese Schicht existiert

Bis einschließlich v1.1 bestanden Pläne nur aus Prosa-Markdown. Das hielt sie prüfbar und agenten-agnostisch, ließ aber nichts übrig, das ein Werkzeug validieren, vergleichen oder konsumieren konnte: kein Konformitäts-Gate, keine Desync-Erkennung zwischen `README.md` und `PROGRESS.md`, keine Möglichkeit für einen Daemon oder eine Cloud-Sitzung, den Planzustand zu kennen, ohne Prosa zu parsen. v1.2 fügt die JSON-Projektion hinzu, ohne Markdown zu degradieren — die Projektion wird aus dem Markdown abgeleitet, so wie eine Lock-Datei aus einem Manifest abgeleitet wird.

## Anordnung

Ein Plan, der die Zustandsschicht verwendet, hat dieses Layout:

```text
.dwp/plans/PLAN_{name}/
├── README.md            ← menschliche Quelle der Wahrheit (unverändert)
├── PROGRESS.md          ← narratives Protokoll (unverändert)
├── PROMPTS.md           ← unverändert
├── manifest.json        ← statische Identität (beim Materialisieren geschrieben)
├── state.json           ← lebendiger Zustand (bei Protokollpunkten neu geschrieben)
├── analysis_results/
└── {N}.task_{...}.md
```

`manifest.json` MUSS genau einmal geschrieben werden, wenn der `create`-Ablauf den Plan materialisiert, und DARF danach NICHT verändert werden, außer bei einer Spezifikationsversions-Migration, die in `PROGRESS.md` vermerkt wird.

`state.json` MUSS vom Agenten bei jedem dieser Protokollpunkte neu geschrieben werden: Plan-Materialisierung (alle Aufgaben `pending`), Aufgabenstart (`in_progress`), jeder Validierungs-Gate-Lauf (Gate-Eintrag wird angehängt oder aktualisiert), Aufgabenabschluss (`completed`, als Teil des Aufgabenabschlussprotokolls in der [DWP-Spezifikation](/spec/dwp-specification#task-completion-protocol)), einem Checkpoint vor jeder geplanten Unterbrechung und einem `blocked`-Stopp.

Beide Dateien MÜSSEN atomar geschrieben werden: in eine temporäre Datei im selben Verzeichnis schreiben, dann über das Ziel umbenennen. Ein abgebrochener Schreibvorgang DARF KEINE abgeschnittene JSON-Datei hinterlassen.

## Wann die Schicht erforderlich ist

- Bei **interaktiver** Ausführung in einem git-Repository ist die Zustandsschicht für neue Pläne EMPFOHLEN und für Pläne vor v1.2 OPTIONAL. Ein Plan ohne sie bleibt konform.
- Bei **unbeaufsichtigter** Ausführung ist die Zustandsschicht ERFORDERLICH.
- In einem **Agenten-Arbeitsbereich** ohne git ist die Zustandsschicht ERFORDERLICH: `state.json` enthält die Wiederherstellungsinformationen, die das git-Protokoll in einem Repository enthält.

## `manifest.json` — Plan-Identität

```json
{
  "schema": "https://deepworkplan.com/schema/plan-manifest/v5.json",
  "spec_version": "5.0.0",
  "name": "PLAN_001_payment_webhooks",
  "title": "Add payment webhook handling",
  "archetype": "individual",
  "rigor": "standard",
  "plan_format": "full",
  "created_at": "2026-06-09T14:00:00Z",
  "created_by": { "agent": "claude-code", "model": "claude-fable-5" },
  "tags": ["backend", "payments"],
  "task_count": 7,
  "parent_plan": null
}
```

`schema`, `spec_version`, `name`, `archetype`, `rigor`, `created_at`, `task_count` und `plan_format` sind ERFORDERLICH.

`archetype` MUSS eines von `individual`, `orchestrator-hub`, `agent-workspace` sein.

`rigor` MUSS eines von `micro`, `standard`, `deep` sein (siehe [Proportionaler Rigor](/spec/dwp-specification#proportional-rigor)).

`plan_format` MUSS eines von `lite`, `full` sein — die bei der Erstellung gewählte Darstellung (siehe [Lite-Pläne](/spec/lite-plans)). Es ist auf Manifest-Ebene unveränderlich: Eine spätere Beförderung von Lite zu Full wird in `state.json` aufgezeichnet, niemals durch Überschreiben des Manifests.

`parent_plan` verknüpft einen Kindplan mit seinem Orchestratorplan (`{repo}:{plan_name}` oder `null`).

`created_by` SOLLTE den erstellenden Agenten und das Modell identifizieren. Es DARF KEINE Geheimnisse, Tokens oder Nutzeridentifikatoren über einen Anzeigenamen hinaus enthalten.

## `state.json` — lebendiger Ausführungszustand

```json
{
  "schema": "https://deepworkplan.com/schema/plan-state/v5.json",
  "plan": "PLAN_001_payment_webhooks",
  "updated_at": "2026-06-09T16:42:10Z",
  "updated_by": { "agent": "claude-code", "model": "claude-fable-5" },
  "status": "in_progress",
  "completed_count": 2,
  "task_count": 7,
  "format": "full",
  "materialization": "ready",
  "approval": "approved",
  "promotion": null,
  "tasks": [
    {
      "id": 1,
      "locator": { "kind": "file", "value": "1.task_webhook_endpoint.md" },
      "title": "Create webhook endpoint",
      "status": "completed",
      "started_at": "2026-06-09T14:10:00Z",
      "completed_at": "2026-06-09T15:02:33Z",
      "commit": "a1b2c3d",
      "gates": [
        {
          "command": "pnpm run test",
          "passes": true,
          "exit_code": 0,
          "last_run": "2026-06-09T15:01:50Z",
          "evidence": "42 passed, 0 failed"
        }
      ],
      "outcome": {
        "tried": ["raw body parsing via middleware"],
        "failed": ["initial signature check used wrong header"],
        "worked": "verify signature against X-Sig header before JSON parse",
        "notes": "stripe-style HMAC; see analysis_results/webhook_notes.md"
      }
    },
    {
      "id": 3,
      "locator": { "kind": "file", "value": "3.task_retry_queue.md" },
      "title": "Add retry queue",
      "status": "in_progress",
      "started_at": "2026-06-09T16:30:00Z",
      "gates": []
    }
  ],
  "checkpoint": {
    "task": 3,
    "step": "instructions:4",
    "at": "2026-06-09T16:42:10Z",
    "note": "queue table migrated; worker loop not yet wired"
  },
  "blocked": null
}
```

Die Aufgabeneinträge eines Lite-Plans verwenden einen `inline`-Lokator, der auf den Anker der Aufgabe in `README.md` verweist, statt auf eine separate Datei — alles andere am Eintrag (Gates, Ergebnis, Status) funktioniert auf dieselbe Weise:

```json
{
  "format": "lite",
  "materialization": "ready",
  "approval": "pre_approved",
  "promotion": null,
  "tasks": [
    {
      "id": 2,
      "locator": { "kind": "inline", "value": "#task-2" },
      "title": "Add retry queue",
      "status": "pending",
      "gates": []
    }
  ]
}
```

### Format, Materialisierung, Genehmigung und Beförderung

`format` MUSS eines von `lite`, `full` sein und spiegelt das `plan_format` des Manifests wider — hier jedoch veränderlich, anders als im Manifest, weil ein Lite-Plan später zu Full befördert werden KANN. `materialization` MUSS eines von `materializing` (der Plan-Ordner wird gerade geschrieben), `ready` (die Materialisierung ist abgeschlossen) oder `promoting` (eine Beförderung von Lite zu Full läuft) sein. `approval` MUSS eines von `pending`, `approved`, `pre_approved` sein; es ist in diesem Schema OPTIONAL, damit ein Plan, der geschrieben wurde, bevor es aufgezeichnet wurde, weiterhin gültig bleibt — ist es nicht vorhanden, gilt die `Approval`-Zeile der README als Wert, und `pending`, wenn keines von beidem vorhanden ist. `promotion` ist `null` außerhalb einer Beförderung, oder ein Objekt, das die Absicht und die Zielaufgaben der Beförderung aufzeichnet, während `materialization` `promoting` ist. Siehe [Lite-Pläne](/spec/lite-plans) für den vollständigen Lebenszyklus, den diese Felder kodieren.

### Aufgabeneinträge

Jede Aufgabe — eine separate Datei in einem Full-Plan oder ein inline-`{#task-N}`-Datensatz in einem Lite-Plan — MUSS genau einen Eintrag in `tasks` haben, identifiziert durch ihre Nummer (`id`) und ihren `locator`. `locator.kind` MUSS `file` (Full — `value` ist der Dateiname der Aufgabe) oder `inline` (Lite — `value` ist der Anker der Aufgabe, `#task-N`) sein.

`status` MUSS eines von `pending`, `in_progress`, `completed`, `blocked`, `skipped` sein. `skipped` ist nur gültig, wenn der Nutzer die Aufgabe explizit über `refine` aus dem Umfang entfernt hat; `state.json` DARF NICHT verwendet werden, um Arbeit stillschweigend zu überspringen.

Ein `completed`-Eintrag MUSS `completed_at` enthalten und, wo der Plan committet, den kurzen `commit`-Hash — das ist der Plan-zu-Code-Rückverfolgbarkeitslink.

### Gate-Einträge

Jeder Lauf eines Validierungsbefehls SOLLTE als Gate-Eintrag aufgezeichnet werden: `command`, `passes` (boolean), `exit_code`, `last_run` und eine kurze menschenlesbare `evidence`-Zeichenkette (eine Zusammenfassungszeile oder ein Pfad unter dem plan-eigenen `analysis_results/` (im eigenen Ordner des Plans, nie im Repository-Root), niemals vollständige Befehlsausgabe).

Eine Aufgabe DARF NICHT in `state.json` als `completed` markiert werden, solange irgendein ihrer Gate-Einträge `passes: false` hat und kein späterer erfolgreicher Lauf vorliegt. Gate-Einträge sind das maschinelle Äquivalent von „niemals als abgeschlossen markieren ohne Beleg" — das Muster eines `passes`-Flags pro Eintrag, das vorzeitigen Abschluss verhindert.

### Ergebnis-Einträge als episodisches Gedächtnis

Eine `completed`-Aufgabe SOLLTE einen `outcome`-Eintrag enthalten: was `tried` (versucht) wurde, was `failed` (fehlschlug), was `worked` (funktionierte) und freie `notes` (Notizen). Jeden Eintrag auf eine Zeile beschränken.

Ergebnis-Einträge machen einen abgeschlossenen Plan zu abrufbarem **episodischem Gedächtnis**: Ein Agent (oder eine Speicher-Indexierungsplattform) kann später nachvollziehen, wie ein Problem gelöst wurde — nicht nur, dass es gelöst wurde. Sie fließen in die aufgaben-lokalen Skills-Dispositionen und den Skills-Abgleich des Final Review ein, der sie beim Mining von Mustern liest. Auf Plattformen wie Hermes, die Agentenspeicher indexieren, machen Ergebnis-Einträge in `state.json` abgeschlossene Pläne direkt über zukünftige Sitzungen abrufbar.

### Checkpoint und blockierter Zustand

`checkpoint` zeichnet den feinkörnigsten Wiederaufnahmepunkt innerhalb der aktuellen Aufgabe auf: die Aufgaben-`id`, einen freien `step`-Lokator, einen Zeitstempel und eine einzeilige Notiz. Ein Agent SOLLTE ihn aktualisieren, wann immer er innerhalb einer Aufgabe pausiert; er MUSS ihn vor jeder geplanten Unterbrechung im unbeaufsichtigten Modus aktualisieren.

`blocked` ist `null` oder `{ "task": N, "reason": "...", "since": "...", "needs": "..." }`. Ein unbeaufsichtigter Agent, der eine Stopbedingung erreicht, MUSS `blocked` setzen, bevor er anhält — so erfährt der nächste Herzschlag eines Daemons oder ein Mensch, warum der Plan gestoppt hat.

## Projektion und Abgleich

Das Markdown MUSS jeden Widerspruch gewinnen. Wenn `state.json` sagt, dass Aufgabe 4 `completed` ist, aber der Plan-README ein nicht markiertes Kästchen zeigt, ist die Zustandsdatei veraltet.

Ein wiederaufnehmender Agent MUSS die README-Checkbox-Liste gegen `state.json` abgleichen, bevor er weitermacht. Bei Desync MUSS er `state.json` aus dem Markdown (und dem git-Protokoll, wo verfügbar) neu erzeugen, den Abgleich in `PROGRESS.md` festhalten und erst dann fortfahren.

Die `verify`-Sub-Skill MUSS Desync als Konformitätsbefund behandeln: berichten, welche Aufgaben nicht übereinstimmen und in welcher Richtung.

Andere Werkzeuge als der ausführende Agent MÜSSEN beide JSON-Dateien als schreibgeschützt behandeln.

## Abgesicherte Zustandsaktualisierungen

Gewöhnliche Fortschritts-Schreibvorgänge laufen über einen mitgelieferten, gezielten Updater statt über ein vollständiges Umschreiben der Datei. Er weist fehlerhaften Zustand rundweg zurück und verweigert es, eine Aufgabe als `completed` zu markieren, ohne dass ein nicht-leerer Gate-Nachweis angehängt ist — für einen Befehl, dessen eigene Ausgabe Pipe-Zeichen enthält, steht eine `--gate-json`-Form zur Verfügung, und der Updater akzeptiert dasselbe geschlossene Gate-Objekt, das oben beschrieben ist. Wiederholungen ersetzen nur ihren eigenen Befehl; ein anderer Befehl behält seinen eigenen, separaten Datensatz. `--block-reason` zeichnet einen Blocker auf; `--resolve-blocker` löst nur den Blocker der aktuellen Aufgabe auf, niemals den einer anderen Aufgabe. Übersprungene Arbeit kann einen Plan niemals `completed` machen. `--reopen-reason` zeichnet die Absicht eines Aufrufers auf, den Plan über `refine` zu ändern — die Änderung und jeder dadurch entwertete Nachweis MÜSSEN zuerst im Aufgabenprotokoll festgehalten werden. `--expected-sha256` weist einen Schreibvorgang gegen einen Zustands-Snapshot zurück, der sich inzwischen weiterbewegt hat. Ein kooperatives `.lock`-Verzeichnis serialisiert gleichzeitige Schreiber; die Sperre eines abgestürzten Schreibers MUSS vor dem Entfernen inspiziert werden, und es wird kein Schutz gegen einen Editor beansprucht, der die Sperre vollständig umgeht. Diese Datensätze behaupten Ergebnisse — sie beweisen selbst nicht, dass ein Befehl ausgeführt wurde oder dass seine Ausgabe semantisch akzeptiert wurde.

## Verifizierte Plan-Veröffentlichung

Vor der Ankündigung des Abschlusses MÜSSEN die fertigen Aufgabenprotokolle (jedes mit seiner **Skills-Disposition** und, im Final Review, seiner **Dokumentations-Entscheidung**), der README-Index und `PROGRESS.md` aus verdienter Quelle und Akzeptanzergebnissen verfasst sein. Die letzte Aufgabe des Plans schließt dann über den mitgelieferten Finalizer ab: Sein terminaler Übergang validiert den abgeschlossenen Kandidaten gegen jedes Plan-Artefakt, bevor er den Zustand schreibt, verifiziert die Dateien danach und zeichnet einen `analysis_results/FINALIZATION.json`-Beleg auf. Ein erfundenes bestehendes Gate DARF diesen Übergang NICHT stützen — der Beleg ist externer Nachweis dessen, was tatsächlich geprüft wurde, niemals seine eigene Voraussetzung. `bash ../verify/conformance.sh --plan PLAN_name` läuft anschließend gegen die tatsächlichen Artefakte auf der Festplatte.

Eine unterbrochene Veröffentlichung hinterlässt eine `.finalizing.json`-Markierung; die normale Verifikation schlägt fehl, bis der Nachweis inspiziert wurde und der Wiederherstellungs-Helfer gegen denselben Kandidaten erfolgreich war — nichts setzt eine Veröffentlichung aufgrund einer Annahme fort. Eine veraltete kooperative Sperre erfordert die Bestätigung, dass kein Schreiber mehr aktiv ist, bevor sie entfernt wird. Nichts in dieser Schicht committet, pusht, führt einen gespeicherten Gate-Befehl aus oder repariert stillschweigend das Markdown des Plans. Ein fehlender Python-Interpreter liefert `UNVERIFIED`, niemals `completed`.

## Nachweis-Wahrheit und Änderungen

Jede Änderung am Umfang, an den Akzeptanzkriterien oder an der Zurückstellung einer Aufgabe trägt einen dauerhaften Änderungsdatensatz: das ursprüngliche Kriterium wörtlich, was beobachtet wurde, die Disposition, den Grund, die dahinterstehende Autorität (Nutzer, Entwickler oder Nachweis), die betroffenen Aufgaben und welcher Nachweis entwertet oder erhalten wurde. Änderungen werden angehängt, niemals rückdatiert; `manifest.json` behält seine Erstellungs-Provenienz und wird niemals umgeschrieben, um zu einem veränderten Live-Umfang zu passen.

Fünf Nachweiszustände beschreiben, wogegen ein Aufgabendatensatz abschließen darf:

- **Abgeschlossene Untersuchung** — echte, aufgezeichnete Arbeit; sie schließt eine Aufgabe nur gegen ein überarbeitetes Kriterium ab, das sie benennt, niemals gegen das Original wie geschrieben.
- **Nicht ausgeführtes Szenario** — als nicht durchgeführt aufgezeichnet; es trägt in keiner Ära bestehenden Nachweis bei.
- **Zurückgestellte Anforderung** — das Kriterium wandert zu einer benannten Zielaufgabe mit aufgezeichneter Autorität; nur diese Änderung schließt die Quelle ab.
- **Fehlgeschlagenes Gate** — bleibt fehlschlagend, bis dieselbe Akzeptanzabsicht erneut ausgeführt wird und besteht; eine Wiederholung ersetzt nur ihren eigenen Befehl.
- **Erreichtes Produktergebnis** — das Kriterium wie geschrieben, verifiziert durch sein eigenes Gate; der einzige Zustand, der eine Aufgabe unverändert abschließt.

Die Durchsetzung ist mechanisch, wo immer die Datensätze es zulassen. Als „durch refine entwertet" markierter Gate-Nachweis ist erhaltene Historie, niemals bestehender Nachweis, und eine abgeschlossene Aufgabe, die sich noch darauf stützt, wird vom Prüfer gemeldet. Ein bestehender Datensatz, dessen eigener Text zugibt, dass die Prüfung nie lief (zum Beispiel „nie betreten", „lief nicht" oder „kann nicht gemessen werden"), ist ein Widerspruch und wird ebenso gemeldet — ebenso eine abgeschlossene Zustandsaufgabe, deren eigenes Protokoll noch `Status: pending` liest. Narrative Widersprüche darüber hinaus — ein Bericht, dessen Schlussfolgerungen seiner eigenen Checkliste widersprechen — erfordern einen menschlichen Prüfer; der Prüfer meldet, was die Datensätze sagen, nicht was die Prosa bedeutet. Ein Nutzer KANN eine begrenzte Ausnahme mit aufgezeichneter Autorität explizit akzeptieren; unbeaufsichtigte Vorabgenehmigung ist niemals eine pauschale Erlaubnis, ein Kernziel aufzugeben, und ein unerfüllbares verpflichtendes Kriterium ist ein Blocker, niemals abgeschlossene Arbeit.

## Die Leseoberfläche für den Planstatus

Ein Werkzeug außerhalb des Pakets — ein Daemon, eine Flottenkarte, ein Dashboard — SOLLTE den Zustand eines Plans über `shared/plan_status.py --dwp <dwp_dir> [--plan <name>] --json` lesen, statt `state.json`, das Journal, Snapshots oder Übergabepakete zu parsen, deren Form der Plan-Generation folgt. Die Ausgabe entspricht [`dwp-plan-status/v1`](https://deepworkplan.com/schema/dwp-plan-status/v1.json), das sich innerhalb von v1 nur additiv ändert.

- **Ein Zustand pro Plan**, in dieser Reihenfolge entschieden: `unknown` (Datensätze nicht lesbar, nie geraten), `completed`, `blocked_human`, `blocked_lead`, `pending_handoff`, `in_progress`, `not_started`.
- **Woran ein Loop handelt:** `approved` (eine Genehmigung verweist auf den aktuellen Vertrag), `began`, `journal_seq` (wächst nur, daran erkennt ein Beobachter Übergänge), `last_activity`, `handoff.written_at` und `orchestration` — `routing`, `scheduling.pool`, `scheduling.worker_exhaustion`, `autonomy.appointment` und `autonomy.successor_kinds` der aktuellen Aufgabe, jeweils `null`, wenn nicht vorhanden.
- **Endgültiger Abschluss:** `completed` ist terminal und trägt `final: true`. Eine Aufgabe, deren einzige unerfüllten Kriterien nur durch die Abnahme eines Menschen geschlossen werden, liest sich als `blocked_human` mit `needs: sign-off: <criterion ids>`, niemals als `completed`.
- **Lanes und Warteschlange:** `lanes` listet die delegierten Lanes aus dem Journal, offene zuerst; `queue` auf oberster Ebene meldet jeden eingereihten Eintrag mit seinem `ready`-Urteil.
- **Nur Lesen, keine Lebendigkeit, keine Offenlegung:** Der Befehl schreibt nichts, sagt nichts darüber, ob ein Agent gerade arbeitet, und gibt Pfade relativ zu `.dwp` zurück. Exit-Codes: `0` Ein Bericht wurde ausgegeben, `2` Nutzungsfehler oder ein unbekanntes `--plan`.

## Der Schritt für die nächste Aktion

Wird ein Agent angewiesen, einen Plan fortzusetzen — durch seinen eigenen Loop, seinen Lead oder einen Daemon —, führt er `shared/next_action.py --plan <plan-dir> [--json] [--nudge]` aus, statt den gesamten Resume-Ablauf. Der Schritt nennt genau eine Aktion: `done`, `blocked` (mit `needs`), `accept_handoff`, `complete`, `gate`, `start`, `stalled` (mit `--nudge`, siehe [Loop Engineering](/de/spec/loop-engineering)) oder `unknown` (Datensätze nicht lesbar oder kein Vertrag: resume verwenden). Die Ausgabe entspricht [`dwp-next-action/v1`](https://deepworkplan.com/schema/dwp-next-action/v1.json), schreibt nichts (mit `--nudge` nur ihre Zählerdatei) und trägt nur IDs, die exakten Gate-Befehle des Vertrags und den `needs` des Blockers. Ein Plan, auf dessen aktuellen Vertrag keine Genehmigung verweist, antwortet `blocked` (C1, Mensch).

Jeder Bericht trägt das Host-Loop-Urteil `loop`: `continue`, solange ein Agent handeln kann, und `stop` genau dann, wenn die Aktion `done`, `blocked`, `stalled` oder `unknown` ist; die Textform endet mit `loop: continue` oder `loop: stop (<reason>)`. Ein Host-Loop — Claude Code `/loop`, Codex `/goal`, eine Headless-Shell-Schleife, `shared/loop.sh` — endet auf dieses Urteil und auf nichts, was der Agent daraus schließt. Seit Paket 8.1.1 trägt der JSON-Bericht zusätzlich `progress`, einen opaken Fingerabdruck des echten Fortschritts des Plans (Zustand, gestartete und geschlossene Aufgaben, erfüllte Kriterien, Blocker, Übergabe): Ein Festhängen ist eine Folge von Fortsetzungs-Prompts mit demselben Fingerabdruck, sodass eine Weigerung oder ein fehlgeschlagener Gate-Lauf nie als Fortschritt zählt, und ein Plan liest sich nie als abgeschlossen, solange seine abgesicherte Schließung noch aussteht. Vergleichen Sie den Fingerabdruck nur auf Gleichheit. Der Schritt fügt keine Befugnis hinzu: Jede Aktion läuft weiterhin über die Gates des Ledgers. Eine Fortsetzungs-Runde liest 12.3 KB an Instruktionen statt der 32–109 KB, die der Resume-Ablauf liest (im Paket gemessene Bytes, keine Tokens).

## Schema-Versionierung

Beide Schemas sind nach URL versioniert. Additive Felder sind innerhalb einer Version erlaubt; das Umbenennen oder Ändern des Typs eines Feldes erfordert eine neue Schema-Version und eine Migrationsnotiz im Spezifikations-Changelog. Diese Revision führt `/v2.json` für beide Schemas ein: Das `file`-Feld des Aufgabeneintrags wird zu einem typisierten `locator` (`{"kind": "file" | "inline", "value": ...}`), das Manifest erhält `plan_format`, und die Zustandsdatei erhält `format`, `materialization`, `approval` und `promotion` — zusammen die Felder, die Lite-Pläne benötigen (siehe [Lite-Pläne](/spec/lite-plans)). `/v1.json`-Manifeste und -Zustandsdateien bleiben gültig und werden niemals stillschweigend auf v2 umgeschrieben; eine `refine`-Sitzung KANN eine gezielt migrieren. Das Feld `spec_version` im Manifest fixiert die DWP-Spezifikationsversion, unter der der Plan erstellt wurde; ein Agent, der auf einen neueren Plan als seine installierte Spezifikation trifft, SOLLTE dies mitteilen, anstatt zu raten.

## v7- und v6-Schemas und Kompatibilität

Das aktuelle 8.x-Paket erstellt standardmäßig **v8**-Pläne. v8 ist eine Vertragsgeneration der v6-Aufzeichnungsschicht: Das [v7-Manifest](https://deepworkplan.com/schema/plan-manifest/v7.json) verweist auf einen [v7-Vertrag](https://deepworkplan.com/schema/plan-contract/v7.json) — den v6-Vertrag plus eine optionale Task-Markierung `parallel_safe` —, und jedes [v7-Journal-Ereignis](https://deepworkplan.com/schema/journal-event/v7.json) kann zusätzlich eine `delegation` aufzeichnen (gestartet, abgeschlossen, fehlgeschlagen, abgebrochen), die für sich allein nie als Evidenz gilt: Das Ergebnis eines Delegierten bleibt eine Behauptung, bis der eigene Runner des Plans es beobachtet. Der Live-Snapshot und das Task-Kontextmanifest werden mit v6 geteilt. Ein Plan mischt nie Generationen, und eine ausdrückliche `v6`-Anforderung materialisiert weiterhin einen v6-Plan.

v6 behält die v5-Methodik bei und ergänzt für neue Pläne eine strengere technische Struktur. Das Identitätsmanifest verweist auf einen versionierten Vertrag; ein Journal, in das nur angehängt wird, erfasst Autorität und Ereignisse; Kontextmanifeste machen die Kontextauswahl pro Aufgabe explizit; der Scheduler verteilt nur zulässige Arbeit; und die Live-Projektion `state.json` ist ein aus dem Journal erzeugter Snapshot. Eine leere Allowlist wird abgelehnt. Dies sind Architekturentscheidungen, kein Beleg für bessere Agentenergebnisse: Die Nichtunterlegenheit der Ergebnisse wurde nicht gemessen.

Die v6-Schemas für Manifest und Live-Snapshot sind:

- `manifest.json` — https://deepworkplan.com/schema/plan-manifest/v6.json (v7: https://deepworkplan.com/schema/plan-manifest/v7.json)
- `state.json` live projection — https://deepworkplan.com/schema/plan-snapshot/v6.json
- Contract — https://deepworkplan.com/schema/plan-contract/v6.json (v7: https://deepworkplan.com/schema/plan-contract/v7.json)
- Journal events — https://deepworkplan.com/schema/journal-event/v6.json (v7: https://deepworkplan.com/schema/journal-event/v7.json)
- Task context manifest — https://deepworkplan.com/schema/context-manifest/v6.json

Die Live-Projektion von v6 ist ein Snapshot und keine umbenannte v5-State-Datei. `plan-state/v5.json` bleibt für v5-Pläne veröffentlicht; `plan-state/v6.json` gibt es nicht. Bestehende v1-, v2- und v5-Pläne behalten ihre aufgezeichnete Schema-Generation und werden nie stillschweigend umgeschrieben.

Neue Pläne erhalten monoton steigende numerische IDs mit mindestens drei Stellen (zum Beispiel `PLAN_001_add_payment_webhooks/`). Da die eingefrorenen v5-Schemas die numerische ID als Wort zählen, bestehen v5-Slugs aus 2–4 Wörtern; v6- und v7-Slugs aus 2–5. Bestehende unnummerierte Ordner `PLAN_<slug>/` bleiben lesbar und werden niemals umbenannt. Wenn nummerierte Pläne vorhanden sind, löst `latest` zum Plan mit der höchsten numerischen ID auf.
