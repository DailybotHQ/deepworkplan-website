---
title: Agentkit
description: "Ein Befehl für jeden Terminal-Coding-Agenten: ein Konto pro Profil, ak pick für das mit dem meisten Spielraum, Autonomie mit Opt-out und headless Läufe."
kind: addon
lang: de
order: 8
---

# Agentkit-Addon

Jeder Terminal-Coding-Agent hat eigene Flags zum Fortsetzen einer Sitzung, eine eigene Art, ein zweites Konto getrennt zu halten, einen eigenen Headless-Modus und einen eigenen Schalter zum Überspringen von Berechtigungsabfragen. **[coding-agents-kit](https://github.com/DailybotHQ/coding-agents-kit)** legt eine einzige Befehlsoberfläche über alle: `ak <kind> [@profile]`.

Dieses Addon integriert das Kit in **DWP v8** (Paket `v8.2.0`) als **headless** Delegationstransport. Es ist optional: Ohne es läuft jede Aufgabe wie bisher in der aktuellen Sitzung. Das Kit selbst ist ein MIT-Produkt, das ohne Deep Work Plan funktioniert.

Deep Work Plan hat vier Säulen: Spec-first, das Repository ist das Harness, Loop engineering und gemessene Effizienz. Addons und Integrationen können Harness und Loop erweitern; die Methodik funktioniert auch ohne sie.

## Was das Kit bietet

- **Eine Grammatik für jede CLI.** `ak claude`, `ak codex`, `ak cursor`, `ak opencode`, `ak pi`, `ak cline`, `ak grok` und `ak antigravity`, dazu Provider-Routen (Z.AI GLM, Azure OpenAI, xAI und die Gemini API), mit denselben Sitzungs-Flags: `-c` setzt fort, `-r <id>` nimmt wieder auf.
- **Profile.** `ak claude @work` führt ein zweites Konto in einem eigenen Home-Verzeichnis aus, getrennt vom ersten.
- **Headless-Läufe.** `ak run <kind> -- "<prompt>"` führt einen Prompt nicht interaktiv aus und gibt einen dokumentierten Exit-Code zurück, optional als ein JSON-Objekt.
- **Bilder und Audio.** Mit `ak image`, `ak audio` und `ak media` kann jeder Agent und jedes Skript Mediendateien von einem Codex-Konto erhalten ([so funktioniert es](#bilder-und-audio)).
- **Ein Doctor.** `ak doctor --json` meldet, welche CLIs installiert sind, die Profile und die Namen der gesetzten Schlüssel — nie deren Werte.
- **Verifizierte Installationen.** `ak install <cli>` installiert eine fehlende CLI über den offiziellen Kanal ihres Herstellers in einer fixierten Version, geprüft gegen einen fixierten sha256-Wert oder die Integritätsangabe der npm-Registry.
- **Vertraute Namen.** Zwei Alias-Presets, ausgeschaltet, bis Sie sie aktivieren: `classic` (`claudex`, `codexx`, `cursorx`, `opencodex`, `pix`, `clinex`, `grokx`) und `providers` (`claude-glm`, `codex-azure`, `codex-xai`, `pi-glm`, …), jeweils ein `ak <kind>`.

## Konten, Kontingent und Kontowahl

Seit `v1.0.1` ist jedes Profil — einschließlich `@default` — ein unabhängiges Konto in einem eigenen Verzeichnis unter dem Profilstamm, was Statuslecks und Anmeldekonflikte verhindert. `ak profiles` listet sie mit ihrem Anmeldestatus und den Namen ihrer Schlüssel auf; `ak profiles --json` liefert Werkzeugen dieselbe Liste (Schema `profiles-v1`). Seit `v0.5.1` meldet der Befehl, wo das Token von Claude Code tatsächlich liegt — `file`, `keychain` (macOS), `none` oder `unknown` —, allein anhand seines Vorhandenseins, ohne das Geheimnis je zu lesen, und erkennt eine Cursor-Anmeldung unter Linux, ob in einem Container oder auf einem Linux-Host. Seit `v0.5.2` benennt `AGENTKIT_DEFAULT_PROFILE_<CLI>` das Konto, das ein bloßes `ak <cli>` verwendet (ein positionelles `@profile` hat weiterhin Vorrang); so wählt ein Dev-Container das Host-Konto, das er teilt. Seit `v0.5.3` fügt `ak codex` `--no-daemon` hinzu, wenn ein mit einem anderen Rechner geteiltes Codex-Home einen Hintergrund-Daemon verzeichnet, der nicht auf diesem Rechner läuft.

`ak usage` (auch `ak status`) listet jedes Konto jeder CLI, die das Kit kennt, eine Zeile pro Konto und Profil unter seiner CLI: Live-Kontingent für Claude-Code-Abonnements (5-Stunden-, Wochen- und Modellfenster), Codex-Anmeldungen über ChatGPT, Schlüssel des Z.AI-Coding-Plans und, seit `v0.7.0`, Google-Anmeldungen von Antigravity unter Linux und in Containern (das Fünf-Stunden- und das Wochenfenster aus agys eigenem `/usage`-Panel). Ein Konto, dessen Kontingent sich nicht lesen lässt, behält seine Zeile: `n/d` mit der Art der Verbindung und dem Grund — Cursor, Grok, xAI, Azure OpenAI, ein Gemini-API-Schlüssel oder eine Antigravity-Anmeldung im macOS-Schlüsselbund — oder `no login` mit dem Befehl, der es anmeldet, sodass die Tabelle auch zeigt, welche Konten jeder CLI verbunden sind. Der Befehl ist schreibgeschützt: Er erneuert nie eine Anmeldung, gibt nie ein Token aus und schreibt nie in ein Profil. `--json` liefert Werkzeugen dieselbe Liste (Schema `usage-v1`). Die Nutzungs-Endpunkte sind anbieterintern und inoffiziell.

`ak pick <kind>` liest dieselben Zeilen und nennt das Konto mit dem meisten Spielraum. `--count N` liefert bis zu N Konten, das beste zuerst; `--exclude @<profile>` hält ein ausgelastetes Konto heraus; `--model` zählt das Wochenfenster eines einzelnen Modells; `--need 5h:40` verweigert die Auswahl ohne so viel Spielraum. `--json` liefert das Schema `pick-v1`.

```bash
ak usage                   # Kontingent jedes Kontos und Profils
ak pick claude --count 3   # die drei Claude-Konten mit dem meisten Spielraum
ak claude @work --trust-cwd  # ein zweites Konto, Ordner vorab vertraut
ak profiles --json         # profiles-v1, für Werkzeuge
ak setup verify            # geordnete Prüfungen, jede mit ihrem Reparaturbefehl
```

`--trust-cwd` (oder `AGENTKIT_TRUST_CWD=1`) vertraut dem Ordner, in dem der Agent startet, im Voraus, sodass Claude Code und Codex ohne ihren Bildschirm zum Ordnervertrauen öffnen. `ak setup probe | verify | docker` ist ein schreibgeschützter Helfer, gesteuert vom Skill `agentkit-setup`, der den Rechner untersucht, die Installation prüft und ein per Tag fixiertes, verifiziertes Container-Rezept erzeugt.

## Mehrere Agenten, mehrere Konten

Der Skill `agentkit-orchestrate` (`ak --skill orchestrate`) bringt einem Agenten bei, Arbeit auf mehrere Agenten, Konten und Anbieter zu verteilen. Seit Kit 1.6.0 nutzt er zwei Befehle statt einer manuellen Schleife: `ak run <kind> --pick --failover N` führt einen headless Delegierten auf dem Konto aus, das `ak pick` benennt, und wechselt nur dann auf ein anderes Konto (oder mit `--fallback` auf einen anderen Kind), wenn der Versuch nie gestartet ist oder ein frischer Nutzungsmesswert zeigt, dass das Konto aufgebraucht ist; `ak fanout run --tasks FILE` führt N Aufgaben als N Lanes aus, jede in ihrem eigenen Git-Worktree auf einem neuen Branch, und gibt ein `fanout-v1`-Ergebnis aus. Das eigene Gate des Repositorys prüft weiterhin jedes Ergebnis. `ak fanout` merged, pusht und rebased nie, und `ak fanout clean` bewahrt nicht committete Arbeit und nicht gemergte Commits, sofern nicht anders angegeben. Das Kit beobachtet, berechnet und führt aus; es plant nie. Der Lead — Sie oder ein Agent, den Sie beauftragt haben — entscheidet, ausschließlich mit Ihren eigenen Konten und im Rahmen der Bedingungen jedes Anbieters.

Für lange, interaktive Lanes läuft jede Lane in einem [Herdr](/kit/herdr)-Pane auf einem eigenen Konto. Das Methodik-Kapitel [Viele Agenten betreiben](/methodology/06-orchestration) beschreibt das gesamte Modell: ein Lead und seine Lanes, nach Spielraum gewählte Konten, Koordination über herdr-peers sowie ein Branch und ein Release pro Repository; [Schwarmautonomie](/de/methodology/07-swarm-autonomy) ergänzt Kapazitätsprüfungen, Übergabe und Lead-Nachfolge.

## Kapazität und Leases

Ab `v0.6.0` kann ein Agent an jeder Aufgabengrenze günstig fragen, wie viel Spielraum sein eigenes Konto hat — das Signal, mit dem ein Schwarm Arbeit weitergibt, bevor ein Konto erschöpft ist ([Schwarmautonomie](/de/methodology/07-swarm-autonomy)).

- **`ak capacity --self --json`** (Schema `capacity-v1`) liefert für das laufende Konto `headroom_pct`, sein `binding_window`, `resets_at` und ein `verdict`: `ok`, `low` (25 % oder weniger), `critical` (10 % oder weniger oder ratenbegrenzt) oder `unknown` (keine Kontingentquelle: Cursor, Grok oder Antigravity unter macOS). Es verwendet die Arithmetik von `ak pick`, sodass beide nie voneinander abweichen, und liest einen Nutzungs-Cache, der 300 Sekunden gehalten wird (`--max-age`), sodass eine Prüfung an jeder Aufgabengrenze günstig bleibt. `--self` ermittelt das Konto, das `ak` gestartet hat; außerhalb eines `ak`-Starts endet es mit Exit-Code 3 und rät nie. `ak usage` liest weiterhin live und aktualisiert den Cache.
- **Schwellenwerte und Übungen.** `AGENTKIT_CAPACITY_LOW` und `AGENTKIT_CAPACITY_CRITICAL` (oder `--low` und `--critical`) verschieben die Schwellenwerte. `AGENTKIT_CAPACITY_CAP=@<profile>=<pct>` kann einen Messwert nur senken — so lässt eine Übung ein Konto knapp erscheinen — und nie eines reicher erscheinen lassen.
- **`ak lease <kind> @<profile> --owner <addr>`** hält ein Konto für eine Lane; `ak lease release …` gibt es frei, sobald ein Nachfolger die Übergabe angenommen hat, und `ak lease ls` listet die Leases auf (Schema `leases-v1`). Ein Codex-Profil nimmt ein einziges Lease — ein Schreiber pro Auth-Datei —, und nur der Besitzer gibt ein Lease frei. Leases laufen ab und sind beratende Einträge aus Zahlen, Profilnamen und Pane-Adressen, nie ein Zugangsdatum.
- **`ak pick <kind> --owner <lead>`** zählt jedes aktive Lease, auch die eigenen des Besitzers: Es ordnet Kandidaten nach `headroom / (1 + leases)` und bietet nie ein verliehenes Codex-Konto an, nicht einmal seinem Inhaber. `--reuse @<profile>` gibt eines der eigenen Leases des Besitzers weiter, etwa an den Nachfolger einer Lane. Ohne `--owner` bleibt die Rangfolge unverändert.

```bash
ak capacity --self --json                        # eigener Spielraum und Urteil dieses Agenten
ak lease claude @work --owner local:w2:p1        # ein Konto für eine Lane halten
ak pick codex --owner local:w1:p1 --count 2      # an andere verliehene Konten überspringen
```

Arbeit bewegt sich nur zwischen den Konten, die Sie für den Plan deklariert haben, im Rahmen der Bedingungen jedes Anbieters: Kein Agent legt ein Konto an, erneuert eine Anmeldung oder verbraucht einen Codex-Reset. Das Deep-Work-Plan-Paket liest das Urteil über seinen eigenen Helfer und macht daraus Weitermachen, Vorbereiten oder Übergeben; ohne das Kit oder mit einer älteren Version wird die Kapazität als unbekannt gemeldet, nie als ok.

## Bilder und Audio

Seit Kit 1.8.0 kann jeder Agent und jedes Skript ein Codex-Konto um Bilder und Audio bitten. Codex generiert mit seiner eigenen Anmeldung; `ak` prüft die Dateien, legt sie dort ab, wo Sie es angegeben haben, und gibt ihre Pfade aus. Codex ist derzeit der einzige Agent, der generiert.

```bash
ak image -o hero.png --aspect 16:9 -- "A lighthouse at dusk, flat illustration, no text"
ak audio -o ding.mp3 --type sfx --seconds 2 -- "One soft bell, close and dry"
ak media -o cover.png -o theme.mp3 -- "A cover and a short theme for a podcast about the sea"
ak media check --json   # welche Konten generieren können und was fehlt
```

**Was Sie brauchen**

- Bilder: ein Codex-Konto, das über ChatGPT angemeldet ist.
- Audio: zusätzlich das Sound-Plugin (`audiogen`), einmal in jedem Profil installiert: Öffnen Sie `ak codex @work`, dann `/plugins`, und wählen Sie Sound. `ak` installiert nie ein Plugin und meldet Sie nie an.
- `ffmpeg`, für jedes Format außer PNG und WAV.

**Was Sie erwarten können**

- `ak` weist nach, dass eine Datei vollständig ist und das Format hat, das ihr Name angibt. Es beurteilt nicht, wie sie aussieht oder klingt: Prüfen Sie das Ergebnis selbst.
- Eine vorhandene Datei wird ohne `--overwrite` nie ersetzt. `--skip-existing` behält die gültigen Dateien und erzeugt nur die fehlenden.
- Jede Generierung zählt gegen die eigenen Limits des Kontos, daher wird nichts automatisch wiederholt.
- Der generierende Agent kann nur in einen privaten Auftragsordner schreiben, unabhängig von der Berechtigungshaltung.
- Eine Anfrage umfasst höchstens 8 Bilder, 8 Referenzdateien (`--ref`) und 180 Sekunden Audio. `ak media batch FILE` führt bis zu 32 Aufträge aus, höchstens 4 gleichzeitig.
- `--new-voice` erlaubt dem Agenten, eine Stimme zu erstellen und im Konto zu speichern. Ohne das Flag endet eine Anfrage, die eine neue Stimme braucht, als `blocked`.

Um einen Codex-Agenten zu beauftragen, der bereits in einem anderen Pane geöffnet ist, schreibt `ak media brief` die Anfrage und `ak media verify` prüft die Dateien, die er zurückgibt. Alle Optionen stehen im [Medien-Leitfaden](https://github.com/DailybotHQ/coding-agents-kit/blob/v1.8.0/docs/media.md) des Kits.

## Installation

```bash
git clone --branch v1.8.0 https://github.com/DailybotHQ/coding-agents-kit && ./coding-agents-kit/install.sh
ak doctor
```

Voraussetzungen: `bash` unter macOS oder Linux und `python3` 3.9 oder neuer; sonst nichts. Windows verwendet `install.ps1`. Fixieren Sie `v1.8.0`: `v0.2.0` und `v0.2.1` werden nicht unterstützt. Prüfen Sie ein Release anhand seines `SHA256SUMS`-Assets.

| Element | Wert |
|---|---|
| Produkt | `DailybotHQ/coding-agents-kit`, Tag `v1.8.0`, Schnittstelle 1 |
| Registry-Schlüssel | `agentkit` in `.dwp/config.json` |
| Transport | headless: ein `ak run` pro Delegiertem in einem eigenen Git-Worktree |
| Stellt bereit | `subagents`, `cancel_children`, `model_routing` |
| Erfordert | die `agent_delegation`-Freigabe des Plan-Vertrags |

**Stabil seit `v1.0.0`.** Die öffentliche Schnittstelle des Kits folgt semantischer Versionierung und ändert sich inkompatibel nur in einer neuen Major-Version: die Befehlsoberfläche (`ak <kind> [@profile]` für jede Art in `providers.toml` sowie jedes Verb mit seinen dokumentierten Flags), die Berechtigungshaltung, Schnittstelle 1 (`ak doctor --json`, `ak env`, die Grammatik und der Umschlag von `ak run`), die JSON-Schemas (`doctor-v1`, `usage-v1`, `pick-v1`, `capacity-v1`, `leases-v1`, `profiles-v1`, `setup-probe-v1`, `setup-verify-v1`) sowie das installierte Layout und die Variablennamen der Env-Datei. `v1.0.0` ändert keinen Befehl, kein Flag, keinen Schlüssel und kein Schema gegenüber `v0.7.1`.

Release 1.2.0 fügt **`ak last`** hinzu: Jeder interaktive Start zeichnet Kind und Profil pro Arbeitsverzeichnis auf; `ak last` startet ihn mit `-c` in jedem Terminal neu (setzt dort die neueste Sitzung fort), `ak last -r` öffnet den CLI-Auswahldialog in diesem Konto, und `ak last ls` listet den Eintrag. Ein Start innerhalb eines Herdr-Panes überlebt auch einen Herdr-Neustart oder Reboot: Der Pane kommt über `ak --resume` im selben Konto zurück, mit dem Schlüssel aus der Env-Datei und unveränderter Berechtigungsposition (`AGENTKIT_HERDR_RESUME=0` schaltet das ab).

Kit v1.3.0 (Interface 1 unverändert) fügt **pick-v2** hinzu: `ak pick --kinds codex,claude` rankt über Kinds hinweg, `--model-for KIND=NAME` überschreibt das Modell je Kind, und `--json` liefert den Startvertrag — `launch.argv` mit `launch.permissions` (`auto` oder `ask`) und einer `qualifies: false`-Form. `--model` wird zu einem Kopf-Flag, das auf das eigene Flag jedes CLIs gemappt wird (codex `-m`) — eine Verhaltensänderung für Skripte, die `--model` durchreichten.

Kit v1.4.0 (Interface 1 unverändert) fügt **`ak update`** hinzu, nur von Menschen aufgerufen: Es bringt ein CLI mit der Verifikation von `ak install` auf die neueste Vendor-Release — discovers, verifiziert, installiert und pinnt das `providers.toml` dieses Kits atomar neu (ein `.bak` bleibt erhalten). `--take-over` ersetzt ein vendor-verwaltetes Symlink, Downgrades werden nur auf Namen hin genehmigt, und das Update zählt erst, wenn PATH die neue Release auflöst.

## Ab coding-agents-kit 1.5.0 (Interface 1)

Diese Version ergänzt `ak run --json` um das Feld `tokens`, das ausschließlich vom CLI gemeldete Zähler enthält (`input`, `output`, `cache_read`, `cache_write` und `total`). Nicht gemeldete Werte bleiben `null`; das Kit schätzt sie nie. `ak usage --json` ergänzt einen `advisory`-Block mit `runs`, `tokens` und `coverage`. Er dient nur zur Information und ändert weder die Kontingentfenster des Anbieters noch das Kapazitätsurteil oder die Zulässigkeit bei `ak pick`.

Wenn `--ask` oder `AGENTKIT_PERMISSIONS=ask` aktiv ist, erzwingt `ak` jetzt den ausdrücklichen Ask-Modus jedes CLI; CLIs ohne Ask-Flag bleiben unverändert. Bei diesem aktiven Opt-out endet `launch.argv` von pick-v2 mit `--ask`. herdr-peers ab v2.0.2 akzeptiert dieses abschließende Argument; v2.0.1 weist es zurück.

## Ab coding-agents-kit 1.5.1 (Interface 1)

Ein Patch-Release; die Form von `ak doctor --json` bleibt unverändert. `ak install` und `ak update` installieren npm-CLIs jetzt mit `--include=optional`, sodass Codex seine plattformspezifische native Binärdatei behält. Eine installierte CLI muss starten (`--version` endet mit 0, geprüft ohne Schlüsselvariablen); andernfalls installiert `ak` sie einmal neu und meldet danach eine fehlgeschlagene Installation mit dem eigenen Fehler der CLI. `ak doctor` markiert eine CLI, die gefunden wird, aber nicht startet, und nennt die Reparatur.

## Ab coding-agents-kit 1.6.0 (Interface 1)

Jede Änderung ist additiv; ohne die neuen Flags bleiben der `ak run`-Umschlag, das argv, das jedes CLI erhält, und die Exit-Codes unverändert.

- **`ak run --pick`** wählt sein eigenes Konto, mit `--failover N` (0–3), `--fallback KIND,…`, `--owner ADDR` für ein Lease pro Versuch und `--exclude @profile`. Es wechselt nur weiter, wenn `--cwd` ein Git-Worktree ist, der exakt so hinterlassen wurde, wie er war; ein einfacher Fehlschlag oder ein Timeout wird nie wiederholt.
- **`ak fanout run|ls|clean`** führt N Aufgaben als N parallele Lanes in ihren eigenen Worktrees aus und gibt ein `fanout-v1`-Ergebnis aus.
- **`ak ps [--all] [--json]`** listet laufende interaktive Sitzungen und das Konto, das jede davon verwendet (`sessions-v1`), ohne einen Anbieter abzufragen; herdr-peers 2.4.0 liest es, um Konten und Nutzung auf seiner Flottenkarte zu zeigen.
- **Ein deklarierter Kontenpool**: `--only @a,@b` oder `AGENTKIT_POOL` hält jede Wahl, Failover eingeschlossen, innerhalb dieser Profile.
- **Eine Modellrichtlinie** in `~/.config/agentkit/models.toml` setzt ein Standardmodell je Kind oder CLI, ein Modell je Aufgabenklasse (`--class reasoning|execution`), eine Deny-Liste und eine Mindestversion. Sie verweigert mit Exit-Code 2 und setzt nie ein anderes Modell ein; ohne die Datei ändert sich nichts.
- `ak usage` zeigt weiterhin den zuletzt bekannten Messwert eines Kontos an, das sich jetzt nicht lesen lässt, abgeblendet und mit Datum versehen, und verwendet ihn nie zur Wahl eines Kontos.
- Neue Schemas `sessions-v1`, `fanout-v1` und `run-envelope-v1`; optionale Schlüssel `last_known` in `usage-v1` und `class` in `pick-v2`.

Kit v1.6.2 ist ein Wartungsrelease ohne Laufzeitänderung.

## Ab coding-agents-kit 1.7.0 (Interface 1)

Ein Minor-Release; Interface 1 bleibt unverändert.

- **Qwen Code** (`ak qwen`): Profile über `QWEN_HOME`, `--yolo` als Autonomie-Flag, `--approval-mode default` unter dem Opt-out und `ak install qwen`, festgelegt auf die npm-Integrität.
- **Lokale Modelle**: `claude-local`, `codex-local`, `opencode-local`, `pi-local` und `qwen-local` leiten jede CLI an ein Modell, das LM Studio (die Standardadresse), Ollama, llama.cpp oder vLLM bereitstellt. `LOCAL_LLM_MODEL` benennt das Modell, das nie angenommen wird, und `LOCAL_LLM_HOST` verlegt den Server.
- **Kind-Aliasse** (`AGENTKIT_KIND_ALIASES`): eigene Namen für jeden Kind, von jedem Befehl akzeptiert; ein Alias verdeckt nie einen Kind oder eine CLI.
- **Omarchy**: `@default` folgt dem Abonnementkonto, das Omarchy für Claude, Codex und Grok ausgewählt hat, und `ak doctor` zeigt einen Omarchy-Abschnitt; `AGENTKIT_OMARCHY=0` schaltet das ab. `ak update` überspringt eine CLI, die einem Distributionspaket gehört, statt eine Kopie zu installieren, die die Systemversion verdeckt.

Kit v1.7.1 ist ein Patch: Die Kinds für lokale Modelle fordern standardmäßig bis zu 8192 Ausgabetokens an (`LOCAL_LLM_MAX_TOKENS`, bisher 4096), und die im Kit mitgelieferten Skills wechseln auf Pack 8.1.7, herdr-peers 2.4.3 und AI Diff Reviewer 3.4.5. Interface 1 bleibt unverändert.

## Ab coding-agents-kit 1.8.0 (Interface 1)

Ein Minor-Release; Interface 1 bleibt unverändert, weil Schlüssel und Flags nur hinzukommen.

- **Medienbefehle**: `ak image`, `ak audio` und `ak media`, beschrieben unter [Bilder und Audio](#bilder-und-audio), sowie der Skill `agentkit-media` (`ak --skill media`).
- **`ak run --resume ID`** gibt einer headless Sitzung einen weiteren Turn, für Claude, Codex, Cursor, OpenCode, Pi, Grok, Antigravity und Qwen Code. Der Umschlag von `ak run` enthält jetzt die `session_id` zum Fortsetzen.
- **Weitere Startmöglichkeiten**: `--with <options> -- "<prompt>"` reicht die eigenen Optionen der CLI durch, `--image FILE` hängt ein Bild an (Codex), `--prompt-file FILE` liest den Prompt aus einer Datei, und `ak <kind> --headless` ist eine andere Schreibweise für `ak run <kind>`.
- **Modelle**: `--model`, `--class` und die Modellrichtlinie gelten jetzt auch für Cursor, Grok und Antigravity.

## Autonomie standardmäßig, mit einem Opt-out, das immer gewinnt

Seit `v0.2.0` startet `ak <kind>` jeden Agenten in **Autonomie**: Es fügt das eigene Autonomie-Flag der CLI hinzu, das nur in der `providers.toml` des Kits hinterlegt ist. Autonomie ist für wegwerfbare oder abgeschottete Umgebungen gedacht, etwa einen Entwicklungscontainer.

Das **Opt-out gewinnt immer**: `--ask` für einen einzelnen Befehl oder `AGENTKIT_PERMISSIONS=ask` in der Umgebung oder in der env-Datei des Kits unterdrückt das Flag, selbst wenn derselbe Befehl `--auto` angibt. Eine Sitzung mit Opt-out gibt das Opt-out an die Agenten weiter, die sie startet. Setzen Sie auf einem Host das Opt-out.

Das Addon schreibt kein Autonomie-Flag aus und übergibt nie `--auto`. Es übergibt `--ask`, wenn ein Plan das Opt-out festhält. Ein Plan, der `agent_delegation` auf einem Host freigibt, akzeptiert autonome Delegierte, die auf ihren eigenen Worktree beschränkt sind — und ein Worktree ist keine Sandbox.

## Was es einem Plan hinzufügt

In einem v7- oder v8-Plan, dessen Vertrag `agent_delegation` freigibt, darf `execute` eine `parallel_safe`-Aufgabe an eine andere CLI übergeben: Es legt einen eigenen Git-Worktree an, führt dort `ak run` mit einem Timeout aus und sammelt das Ergebnis in `analysis_results/delegations/` des Plans. Das Ergebnis ist `asserted`-Evidenz, bis der eigene Gate-Runner des Plans es beobachtet. Das Abbrechen eines Delegierten beendet seinen gesamten Prozessbaum.

## Agentkit oder Herdr

| Situation | Verwenden |
|---|---|
| Eine abgegrenzte `parallel_safe`-Aufgabe mit deklarierter Ausgabe | Agentkit (headless) |
| Die Aufgabe erfordert Interaktion, läuft lange oder befindet sich auf einem anderen Rechner | [Herdr](/kit/herdr) (ein Peer in einem Pane) |

Beide lassen sich kombinieren: herdr-peers kann einen Peer in einem Pane mit der Umgebung starten, die `ak env <kind> @profile` ausgibt. Für viele Lanes gleichzeitig siehe [Viele Agenten betreiben](/methodology/06-orchestration).

herdr-peers 2.0.0 verwendet diese Schnittstelle für sein optionales Autopilot-Gehirn: `ak pick --kinds ... --json` liefert den pick-v2-Startvertrag; Herdr validiert ihn, verlangt `launch.permissions: ask` und startet anschließend das zurückgegebene `launch.argv`. Das Gehirn kann keine Autonomie- oder Bypass-Flags aktivieren. `ak update` wird weiterhin nur von Menschen aufgerufen; das Gehirn aktualisiert nie CLIs.

## Hinweise

Optional und nie erforderlich. Werte von API-Schlüsseln werden nie ausgegeben, protokolliert oder in eine Konfigurationsdatei geschrieben; die dokumentierte Ausnahme ist Cline, das seinen Schlüssel über die Befehlszeile erhält. Die Ergebnisextraktion für OpenCode, Pi, Cline und Grok basiert auf der Herstellerdokumentation und wurde noch nicht mit echten Konten erprobt; unbekannte Ausgaben fallen auf Rohtext zurück.
