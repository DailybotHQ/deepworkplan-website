---
title: "Das Deep Work Plan Kit"
description: "Die Skill und ihre neun Sub-Skills, Befehle, Agenten-Adapter, Onboarding-Presets, Opt-in-Addons und Beispiele, die Deep Work Plan überall ausführbar machen."
lastUpdated: 2026-11-16
---

Deep Work Plan hat vier Säulen: Spec-first, das Repository ist das Harness, Loop engineering und gemessene Effizienz. Addons und Integrationen können Harness und Loop erweitern; die Methodik funktioniert auch ohne sie.

## Das Deep Work Plan Kit

Das Kit ist alles, was Sie brauchen, um die Methodik in der Praxis auszuführen. Es wird aus
`DailybotHQ/deepworkplan-skill` installiert:

```bash
npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.2.0 --skill deepworkplan -y
```

Das aktuelle 8.x-Paket erstellt neue Pläne standardmäßig mit dem v8-Vertrag (`plan-contract/v8`). Pläne der Generationen v7, v6 und v5 behalten ihre aufgezeichnete Generation; eine Migration erfolgt nur über eine ausdrückliche `refine`-Migration.

### Die Skill und ihre Sub-Skills

Die Deep Work Plan Skill ist ein Router plus neun Sub-Skills:

- **create** — ein Ziel in einen strukturierten Plan zerlegen (`/dwp-create`).
- **execute** — einen Plan Aufgabe für Aufgabe ausführen und jedes Gate validieren (`/dwp-execute`).
- **refine** — Aufgaben hinzufügen, entfernen oder umordnen, während abgeschlossene Arbeit bewahrt wird (`/dwp-refine`).
- **resume** — den Zustand rekonstruieren und einen unterbrochenen Plan fortsetzen (`/dwp-resume`).
- **status** — über den Fortschritt berichten, ohne Änderungen vorzunehmen (`/dwp-status`).
- **verify** — Repository- und Plankonformität objektiv prüfen (`/dwp-verify`).
- **onboard** — ein Repository AI-first machen (`/deepworkplan-onboard`).
- **author** — die eigenen Skills, Agenten und Befehle des Repositorys erstellen oder weiterentwickeln (`/skill-create`, `/agent-create`).
- **upgrade** — bringt eine installierte Skill sicher auf ein neueres Release (`/dwp-upgrade`).

### Befehle

Schlanke Slash-Befehle delegieren an die Sub-Skills und Addons:

- `dwp-create`, `dwp-execute`, `dwp-refine`, `dwp-resume`, `dwp-status`, `dwp-verify`, `dwp-upgrade` — die Plan-Ausführen-Verifizieren-Schleife.
- `skill-create`, `agent-create` — delegieren an die author-Sub-Skill.
- `lib-upgrade` — delegiert an das dependency-upgrade-Addon (nur installiert, wenn dieses Addon angenommen wird).

### Adapter

Schlanke Integrationen je Agent für Claude Code, Cursor, OpenAI Codex, GitHub Copilot, Google Gemini, OpenCode, Windsurf, Cline, Antigravity, OpenClaw, Hermes sowie Cloud- und Hintergrund-Agenten (Claude Code Remote-Tasks, Codex Cloud, Jules-Klasse). OpenClaw und Hermes sind autonome Agenten-Plattformen, die Pläne unter dem unbeaufsichtigten Ausführungsprofil ausführen, gesteuert durch Heartbeat- oder Cron-Scheduling.

### Onboarding-Presets

Reasoning-Leitfäden je Stack, die der onboard-Ablauf nutzt, um Dokumentation, Skills und Validierungsbefehle anzupassen —
niemals Vorlagen. Sechs Presets: Django, Vue + Vite, Astro/Svelte, Node/TS-Service, Python-Package/CLI
und ein generischer Fallback.

### Addons (Opt-in)

Fähigkeiten, die der onboard-Ablauf einem Repository hinzufügt. Sieben sind optional und nie Teil der AI-first-Baseline; die lokale Überprüfung des AI Diff Reviewer ist seit Standard 2.3.0 erforderlich:

- **Devcontainer** — ein reproduzierbarer, isolierter Dev-Container mit persistenter AI-CLI-Authentifizierung.
- **Dailybot** — Berichterstattung über den Plan-Lifecycle (Kickoff, signifikante Aufgabe, blockiert, Abschluss) für Teams, die Dailybot nutzen, plus Zugriff auf die vollständige Dailybot-Agent-Skill (3.25.7: Chat, Check-ins, Formulare, Ask AI, Plan, Per-Repo-API-Keys und mehr).
- **Dependency-Upgrade** — paketmanager-agnostische, chargenweise, validierte, rücknehmbare Upgrades.
- **Design system** — eine interface-bezogene `DESIGN.md` (unter `docs/DESIGN.md`, von `AGENTS.md` referenziert), die aus der echten Designquelle des Repos abgeleitet wird, mit Profilen für visuelle UI, gestylte CLI-Ausgabe und konversationales Messaging, damit Agenten markenkonforme Interface-Ausgaben erzeugen; wird ein Designsystem erkannt, ist das Angebot verpflichtend, die Installation aber zustimmungsgesteuert — das visuelle Profil ist bei Erkennung dringend empfohlen, die CLI- und konversationalen Profile werden bei Erkennung empfohlen und stets erfragt.
- **AI Diff Reviewer** — die erforderliche lokale Überprüfung: Das Onboarding installiert [AI Diff Reviewer](https://github.com/DailybotHQ/ai-diff-reviewer) v3 + `.review/extension.md`, und der Sicherheitstest jedes Final Review führt sie aus; das optionale Flow B fügt ein CI-PR-Merge-Gate hinzu, das dieselbe Extension teilt, explizit angeboten und niemals ungefragt installiert.
- **[Herdr](/de/kit/herdr)** — interaktive Delegation: Ein Plan übergibt eine begrenzte Aufgabe an einen Coding-Agenten in einem anderen Herdr-Pane und zeichnet dessen einzige autorisierte Antwort auf.
- **[DeepWorkPlan Vim](/de/kit/vim)** — der Terminal-Editor zum Prüfen dessen, was Coding-Agenten geändert haben: Datei-Explorer, Dateisuche und Git-Diff in zwei Spalten.
- **[Agentkit](/de/kit/agentkit)** — ein einziger `ak`-Befehl für jeden Terminal-Coding-Agenten und Headless-Delegation begrenzter Planaufgaben.

### Ökosystem

**Die Methodik funktioniert allein. Addons verstärken sie.** Jedes Addon ist ein schlanker Integrator innerhalb des Deep Work Plan Skills, per Tag an ein Produkt mit eigenem Repository, eigenem Release und eigener Schnittstellenversion fixiert. Jedes Produkt funktioniert ohne Deep Work Plan, und kein Addon ist erforderlich.

- **Deep Work Plan Skill** — Pläne erstellen, ausführen, verifizieren, fortsetzen und verfeinern. Benötigt kein Addon.
- **[herdr](/de/kit/herdr)** — Peers in Herdr-Panes, auf jeder Maschine: interaktive Delegation mit genau einer autorisierten Antwort. Fixiert auf `herdr-peers@v2.6.0`.
- **[agentkit](/de/kit/agentkit)** — Ein einziger Befehl ak für jeden Terminal-Coding-Agenten: Autonomie standardmäßig mit einem Opt-out und Headless-Delegation in einem Worktree. Fixiert auf `coding-agents-kit@v1.8.0`.
- **[devcontainer](/de/kit/devcontainer)** — Der eigene Dev-Container jedes Repositorys aus einer einzigen Vorlage: Agenten über ak, Herdr in beide Richtungen, SSH-Schlüssel nur per Opt-in. Fixiert auf `devcontainer-kit@v1.6.0`.
- **[vim](/de/kit/vim)** — Der Terminal-Editor zum Prüfen dessen, was Agenten geändert haben: Explorer, Dateisuche und Diff in zwei Spalten. Fixiert auf `deepworkplan-vim@v2.0.1`.

Die Addon-Registry und die Deskriptoren werden in Deep Work Plan v8 ausgeliefert: `v8.2.0`

### Beispiele

Durchgearbeitete Vorher-Nachher-Anleitungen.

- [Das Kit durchstöbern](/kit)
- [Schnellstart](/quickstart)
- [Beispiele ansehen](/examples)
