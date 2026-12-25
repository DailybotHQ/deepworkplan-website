---
title: "DWP v8: spec-first mit geschlossenem Zyklus"
description: "Deep Work Plan v8 verbindet spec-first-Pläne, das Repository als Harness, Loop engineering und gemessene Effizienz; der Zyklus schließt genehmigte Pläne ab."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: de
order: 0
featured: true
sourceLabel: "Skill-Release v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Skill-Release v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Skill-Release v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Skill-Release v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Skill-Release v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Skill-Release v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Skill-Release v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Skill-Release v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Skill-Release v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Skill-Release v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Skill-Release v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Skill-Release v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Skill-Release v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Skill-Release v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (normativ, v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering im Spezifikationsreader"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Schema plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Schema journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Schema plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Schreiber der Planwarteschlange (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Skill-Release v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Skill-Release v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Skill-Release v7.12.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.2"
  - label: "herdr-peers v1.3.0"
    url: "https://github.com/DailybotHQ/herdr-peers/releases/tag/v1.3.0"
  - label: "herdr-peers v2.0.0"
    url: "https://github.com/DailybotHQ/herdr-peers/releases/tag/v2.0.0"
  - label: "herdr-peers v2.1.0"
    url: "https://github.com/DailybotHQ/herdr-peers/releases/tag/v2.1.0"
  - label: "coding-agents-kit v1.3.0"
    url: "https://github.com/DailybotHQ/coding-agents-kit/releases/tag/v1.3.0"
  - label: "coding-agents-kit v1.4.0"
    url: "https://github.com/DailybotHQ/coding-agents-kit/releases/tag/v1.4.0"
  - label: "coding-agents-kit v1.5.2"
    url: "https://github.com/DailybotHQ/coding-agents-kit/releases/tag/v1.5.2"
  - label: "devcontainer-kit v1.3.0"
    url: "https://github.com/DailybotHQ/devcontainer-kit/releases/tag/v1.3.0"
---

Deep Work Plan v8 verbindet vier Ideen: spec-first-Entwicklung, das Repository als Agenten-Harness, Loop engineering und gemessene Effizienz. Der Arbeitssatz lautet: „Spec-first, loop-closed: Das Repository ist das Harness und der Plan läuft selbst bis zum Abschluss.“

## Die vier Säulen

1. **Spec-first.** Plan und Spezifikation sind die dauerhafte Quelle der Wahrheit, mit ausdrücklichen Abnahmekriterien und Validierungstoren.
2. **Das Repository ist das Harness.** Kontext, Werkzeuge, Kontrollregeln und fortsetzbarer Zustand liegen beim Code, damit verschiedene Agenten mit demselben Repository arbeiten.
3. **Loop engineering.** Ein genehmigter Plan kann seinen aufgezeichneten Lebenszyklus bis zum Abschluss durchlaufen.
4. **Gemessene Effizienz.** Effizienz wird in Instruktionsbytes pro Ablauf angegeben, mit einem veröffentlichten Messpfad; Token-Prozentsätze werden nicht abgeleitet.

## Was Loop engineering bedeutet

Der Plan registriert eine Leitung und eine geordnete Nachfolge. Ein Mensch startet den optionalen Herdr-Daemon mit `herdr-peers autopilot --loop`; seine Anstöße fordern die Leitung zum Fortfahren auf, ohne neue Befugnisse zu erteilen. Ist die Leitung nicht mehr verfügbar, kann der Ablauf einen eingetragenen Nachfolger um die Übernahme bitten. Planereignisse können den Dailybot-Notifier des Pakets erreichen; die Flottenansicht zeigt Agenten und Pläne auf aktivierten Maschinen. Der Mensch bleibt für den Start des Daemons verantwortlich; das Herdr-Addon ist optional.

## Releases mit der Funktionalität

Die Härtung des Pakets v7.11.0 sowie die Planregistrierung und Benachrichtigungen aus v7.12.x liefern die Planmechanik. herdr-peers v1.3.x ergänzt Ablauf, Berichte und Flottenansicht; v2.0.0 ergänzt das Brain für Protokoll 2 und den Warteschlangen-Consumer. coding-agents-kit v1.3.0 liefert den pick-v2-Startvertrag, v1.4.0 den verifizierten Updater. herdr-peers v2.1.0 liest strukturierte v8-Blocker; coding-agents-kit v1.5.0 ergänzt eine Tokenmessung ausschließlich für gemeldete Werte. Die Addon-Deskriptoren des Pakets 8.0.0 pinnen herdr-peers v2.1.0, coding-agents-kit v1.5.0 und devcontainer-kit v1.3.0. Die getaggten Releases sind oben verlinkt. Das Paket funktioniert ohne diese optionalen Addons.

## Der v8-Vertrag

Release 8.0.0 implementiert den DWP-Standard 8.0.0. Neue Pläne werden mit `plan-contract/v8` erstellt; v7-, v6- und v5-Pläne behalten ihre aufgezeichnete Generation und wechseln nur durch eine ausdrückliche Migration mit `refine migrate`. v8-Pläne behalten die Linie `plan-manifest/v7`; `journal-event/v7` bleibt für bestehende Pläne unterstützt. Die normative Quelle ist `LOOP_ENGINEERING.md`, ergänzt durch drei veröffentlichte Schemata.

- **Der `autonomy`-Block.** Ein optionaler, geschlossener Block in `plan-contract/v8`, der die Ablaufbefugnisse des Plans festhält: `stall_budget` (1–10, Standard 3), `promptable`-Panes (Standard: nur die Leitung), `notify`-Ziele (Standard: keine), `brain` (Standard: `false`) und `queue` (`prompt-lead`, `launch` oder `none`, Standard `none`). Fehlt der Block, gelten alle Standardwerte und der Mensch bleibt zuständig für die Lösung.
- **Strukturierte Blocker.** Ein Blocker ist ein `blocker`-Ereignis von `journal-event/v8`, das nur über den Ledger-Helper erstellt und aufgelöst wird. Es enthält eine Aufgabe, einen Grund, eine Zeile `needs`, eine erforderliche Klasse C1 bis C7 und optional einen Resolver. `resolver: lead` wird für C1, C2, C5 und C6 abgelehnt; der Ablauf bittet die Leitung nur bei einem Blocker um Lösung, den der Plan selbst mit `resolver: lead` markiert hat. `state.json` wird zu `plan-snapshot/v8`, mit aktivem Blocker und abgeleitetem Status `blocked`; `PROGRESS.md` beginnt mit einem vierzeiligen Kopf: Ziel, aktuelle Aufgabe, nächste Aktion und Bedarf.
- **Die Planwarteschlange.** `.dwp/queue.json` (`dwp-queue-v1`) wird nur von `shared/queue.py` des Pakets oder einem Menschen geschrieben. Bei Freigabe hängt `create` einen Plan an; der Herdr-Daemon liest die Warteschlange nur. Sie fasst höchstens 64 Pläne und führt pro Repository jeweils einen Plan aus, sofern dieser nicht `parallel: true` setzt. Eine beschädigte Warteschlange unterbricht den Lebenszyklus nicht.

## Release 8.1.0: Host-Loops

Release 8.1.0 ist additiv. Ein Plan läuft nun innerhalb des eigenen Loops eines einzelnen Agenten bis zum Abschluss: über Claude Code `/loop`, Codex `/goal` oder eine beliebige Headless-CLI durch `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Jede Runde führt den Schritt für die nächste Aktion aus (`dwp-next-action/v1`), der genau eine Aktion nennt und mit `loop: continue` oder `loop: stop` endet; die Festhängen-Regel hält einen Blocker fest, statt sich zu drehen. Ein Daemon liest Pläne über `dwp-plan-status/v1`, und `plan-contract/v8` erhält die optionalen Felder `tasks[].routing`, `autonomy.appointment` und `autonomy.successor_kinds`. Gemessen: Ein Plan mit zwei Aufgaben lief über `loop.sh` mit `claude -p` in 34 s und mit `codex exec` in 2 min 25 s bis zum Abschluss; interaktive `/loop`- und `/goal`-Sitzungen wurden nicht gemessen. Die Addon-Deskriptoren pinnen herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 und Dailybot v3.25.1.

## Release 8.1.1: Korrekturen für unbeaufsichtigte Loops

Release 8.1.1 ist ein Patch aus einem unabhängigen Audit der Loop-Oberflächen. Ein v8-Plan liest sich nicht mehr als abgeschlossen, solange seine abgesicherte Schließung noch aussteht; `plan_status` und `next_action` teilen sich eine Abschlussprüfung. Ein Festhängen wird nun anhand eines Fortschritts-Fingerabdrucks gemessen, der als additives Feld `progress` von `dwp-next-action/v1` offengelegt wird, sodass Weigerungen und fehlgeschlagene Gate-Läufe nicht mehr als Fortschritt aussehen. Außerhalb von Herdr erhält jeder `loop.sh`-Lauf eine Sitzungsidentität, sodass der nächste Lauf eine Übergabe annehmen kann, und das Leerlauf-Budget des Loops steht standardmäßig auf dem `autonomy.stall_budget` des Plans. Läufe bis zum Abschluss wurden headless mit `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` und Antigravitys `agy -p` verifiziert; ein Lauf der Gemini-CLI wird nicht behauptet, weil sich das Testkonto nicht anmelden konnte. Die Agentenerstellung schreibt die abstrakte Stufe nicht mehr als `model:` eines Agenten, und verify warnt bei einem Agenten, der sie trägt. Der Deskriptor des AI Diff Reviewer wechselt zu v3.4.1. Release 8.1.2 ändert nur den Deskriptor von Dailybot, der mit unveränderter Schnittstelle und 18 Fähigkeiten auf v3.25.2 wechselt. Release 8.1.3 lässt den Schritt für die nächste Aktion in den Needs eines Abschlusses eine Invariante nennen, die nie ausgewertet oder vor dem Start der Aufgabe ausgewertet wurde, und stellt klar, dass die Bereitschaftsprüfung des Schedulers Aufgaben nur ordnet, während authorize und complete die Haltepunkte sind; keine Schnittstellenänderung. Release 8.1.4 zählt jede offene Delegation als eigenen Punkt der noch ausstehenden Schließung und lässt alle Addon-Deskriptoren zu den finalen Releases der Welle wechseln: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 und deepworkplan-vim v1.1.2. 8.1.5 lässt die Addon-Deskriptoren zu den nachfolgenden Patches wechseln: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 und AI Diff Reviewer v3.4.4.

## Release 8.1.6: Verifikationslücken geschlossen

Release 8.1.6 schließt Verifikationslücken. `ledger.py gate` erfasst beobachtete Evidenz nur noch für den Check, den das `gate_intent` der Aufgabe für das Kriterium deklariert, verglichen als Shell-Wörter; jeder andere Befehl wird abgelehnt und nichts wird erfasst, und die Konformitätsprüfung schlägt bei einem Journal fehl, das bereits einen solchen Lauf enthält. Ein v8-Plan wird nie als fertig gemeldet, solange sein Final Review aussteht: Das `done` des Next-Action-Schritts trägt das additive Feld `final_review` (`owed` oder `recorded`), und solange das Review aussteht, startet `loop.sh` den Agenten einmal mit einem Final-Review-Prompt und endet mit Exit-Code 7, statt den Plan als abgeschlossen zu melden. Ein Consumer, der diese Ausgabe gegen eine ältere Kopie des Schemas `dwp-next-action/v1` validiert, muss diese Kopie aktualisieren. `materialize` eines v8-Vertrags verlangt `analysis_results/HUMAN_NOTE.md`, die wörtliche Anfrage, und das geführte Review ist vor der Materialisierung definiert. Die Portabilitätsaussagen nennen ihre Evidenzstufe je Agent, und die Release-Automatisierung installiert mit der skills-CLI 1.11.0, die `--force` ablehnt. Release 8.1.7 hebt die Addon-Deskriptoren auf coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 und Dailybot v3.25.7. Release 8.1.8 ändert nur die Pins der Deskriptoren: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 und devcontainer-kit v1.5.3.

## Release 8.2.0: Bilder und Audio und ein neuer Editor

Release 8.2.0 unterstützt die neuen Releases von vier Addon-Produkten; kein Vertrag und kein Schema ändert sich. Die Deskriptoren pinnen coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 und devcontainer-kit v1.6.0.

- **Bilder und Audio in einem Plan.** Eine Aufgabe, die die zu erzeugenden Dateien nennt, kann sie von einem Codex-Konto mit `ak image` oder `ak audio` generieren lassen oder einen Peer-Agenten über Herdr darum bitten. Dafür braucht es die Freigabe `agent_delegation` des Plans und ein Codex-Konto, das mit ChatGPT angemeldet ist; Audio braucht zusätzlich das Sound-Plugin. Das Kit prüft, ob eine Datei vollständig ist, nicht, ob sie richtig aussieht oder klingt.
- **Folge-Turns.** Solange die Aufgabe noch offen ist, kann ein Lead einem headless Delegierten mit `ak run --resume` im selben Worktree eine Korrektur schicken.
- **DeepWorkPlan Vim 2** ist ein neuer Editor zum Prüfen dessen, was Agenten geändert haben, unter der MIT-Lizenz und ohne Plugins. Er hat weder Plan-Browser noch Lanes-Ansicht noch Markdown-Vorschau, daher aktualisiert ein Agent eine Installation von Version 1 nur nach einem ausdrücklichen Ja.
- **Windows.** Der Helper von herdr-peers und sein Autopilot laufen dort nativ.
- **Eine klarere Warnung.** Ein installiertes `vim`- oder `devcontainer`-Produkt, dessen Schnittstelle das Pack nicht unterstützt, gibt jetzt seine Warnung aus; vorher blieb es stumm.

Die letzte v7-Version war **7.12.2**.

Installierte Skill-Version: **8.2.0**.
