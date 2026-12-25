---
title: "DWP v8: spec-first, con ciclo chiuso"
description: "Deep Work Plan v8 unisce piani spec-first, repository come harness, Loop engineering ed efficienza misurata; il ciclo completa i piani approvati."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: it
order: 0
featured: true
sourceLabel: "Release dello skill v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Release dello skill v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Release dello skill v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Release dello skill v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Release dello skill v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Release dello skill v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Release dello skill v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Release dello skill v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Release dello skill v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Release dello skill v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Release dello skill v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Release dello skill v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Release dello skill v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Release dello skill v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (normativo, v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering nel lettore della specifica"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Schema plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Schema journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Schema plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Scrittura della coda dei piani (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Release dello skill v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Release dello skill v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Release dello skill v7.12.2"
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

Deep Work Plan v8 riunisce quattro idee: sviluppo spec-first, repository come harness dell’agente, Loop engineering ed efficienza misurata. La frase guida è: «Spec-first, loop-closed: il repository è l’harness e il piano procede da sé fino al completamento».

## I quattro pilastri

1. **Spec-first.** Piano e specifica sono la fonte durevole di verità, con criteri di accettazione e controlli di convalida espliciti.
2. **Il repository è l’harness.** Contesto, strumenti, regole di controllo e stato riprendibile vivono insieme al codice, così agenti diversi lavorano dallo stesso repository.
3. **Loop engineering.** Un piano approvato può avanzare lungo il ciclo di vita registrato fino al completamento.
4. **Efficienza misurata.** L’efficienza è espressa in byte di istruzioni per flusso, con un percorso di misurazione pubblicato; non si deducono percentuali di token.

## Cosa significa Loop engineering

Il piano registra un responsabile e una successione ordinata. Una persona avvia il daemon Herdr facoltativo con `herdr-peers autopilot --loop`; i suoi promemoria chiedono al responsabile di continuare senza concedere nuova autorità. Se il responsabile non è disponibile, il ciclo può chiedere a un successore elencato di subentrare. Gli eventi del piano possono raggiungere il notificatore Dailybot del pacchetto e la vista fleet mostra agenti e piani sulle macchine abilitate. L’avvio del daemon resta responsabilità della persona e l’addon Herdr è facoltativo.

## Release che forniscono i meccanismi

Il rafforzamento del pacchetto v7.11.0 e le release v7.12.x per registrazione dei piani e notifiche forniscono i meccanismi lato piano. herdr-peers v1.3.x aggiunge ciclo, report e vista fleet; v2.0.0 aggiunge brain del protocollo 2 e consumer della coda. coding-agents-kit v1.3.0 fornisce il contratto di avvio pick-v2 e v1.4.0 aggiunge l’aggiornamento verificato. herdr-peers v2.1.0 legge i blocker strutturati di v8 e coding-agents-kit v1.5.0 misura solo i token riportati. I descrittori addon del pacchetto 8.0.0 fissano herdr-peers v2.1.0, coding-agents-kit v1.5.0 e devcontainer-kit v1.3.0. Le release con tag sono collegate sopra. Il pacchetto funziona anche senza questi addon facoltativi.

## Il contratto v8

La release 8.0.0 implementa lo standard DWP 8.0.0. I nuovi piani sono creati con `plan-contract/v8`; quelli v7, v6 e v5 mantengono la generazione registrata e migrano solo con un `refine migrate` esplicito. I piani v8 mantengono la linea `plan-manifest/v7`, e `journal-event/v7` resta supportato per i piani esistenti. La fonte normativa è `LOOP_ENGINEERING.md`, insieme a tre schemi pubblicati.

- **Il blocco `autonomy`.** Blocco facoltativo e chiuso di `plan-contract/v8` che registra l’autorità del ciclo: `stall_budget` (1–10, predefinito 3), pane `promptable` (predefinito: solo il responsabile), destinazioni `notify` (predefinito: nessuna), `brain` (predefinito: `false`) e `queue` (`prompt-lead`, `launch` o `none`, predefinito `none`). Se il blocco è assente, valgono tutti i valori predefiniti e la risoluzione resta affidata alla persona.
- **Bloccanti strutturati.** Un blocco è un evento `blocker` di `journal-event/v8`, creato e risolto solo tramite l’helper del ledger, con attività, motivo, una riga `needs`, classe obbligatoria da C1 a C7 e resolver facoltativo. `resolver: lead` è rifiutato per C1, C2, C5 e C6; il ciclo chiede al responsabile di risolvere solo un blocco che il piano stesso ha contrassegnato con `resolver: lead`. `state.json` diventa `plan-snapshot/v8`, con blocco attivo e stato `blocked` derivato; `PROGRESS.md` inizia con un’intestazione di quattro righe: obiettivo, attività corrente, prossima azione e necessità.
- **La coda dei piani.** `.dwp/queue.json` (`dwp-queue-v1`) viene scritta solo da `shared/queue.py` del pacchetto o da una persona; all’approvazione `create` aggiunge un piano e il daemon Herdr legge soltanto la coda. Contiene al massimo 64 piani ed esegue un piano per repository alla volta, salvo `parallel: true`. Una coda danneggiata non interrompe il ciclo di vita.

## Release 8.1.0: cicli dell’host

La release 8.1.0 è additiva. Un piano ora arriva al completamento dentro il ciclo proprio di un singolo agente: Claude Code `/loop`, Codex `/goal` oppure qualsiasi CLI headless tramite `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Ogni turno esegue il passo di prossima azione (`dwp-next-action/v1`), che nomina esattamente una sola azione e termina con `loop: continue` o `loop: stop`; la regola di stallo registra un blocco invece di girare a vuoto. Un daemon legge i piani tramite `dwp-plan-status/v1`, e `plan-contract/v8` guadagna `tasks[].routing`, `autonomy.appointment` e `autonomy.successor_kinds` facoltativi. Misurato: un piano di due attività è arrivato al completamento tramite `loop.sh` con `claude -p` in 34 s e con `codex exec` in 2 min 25 s; le sessioni interattive `/loop` e `/goal` non sono state misurate. I descrittori addon fissano herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 e Dailybot v3.25.1.

## Release 8.1.1: correzioni dei cicli non presidiati

La release 8.1.1 è una patch nata da un audit indipendente delle superfici del ciclo. Un piano v8 non risulta più completato finché la sua chiusura protetta è ancora dovuta; `plan_status` e `next_action` condividono un unico controllo di completamento. Uno stallo ora viene misurato con un’impronta dei progressi, esposta come campo additivo `progress` di `dwp-next-action/v1`, così rifiuti ed esecuzioni di gate fallite non sembrano più progressi. Fuori da Herdr ogni esecuzione di `loop.sh` riceve un’identità di sessione, così l’esecuzione successiva può accettare un passaggio di consegne, e il budget di inattività del ciclo ha come predefinito l’`autonomy.stall_budget` del piano. Le esecuzioni headless fino al completamento sono state verificate con `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` e `agy -p` di Antigravity; un’esecuzione con la CLI Gemini non viene rivendicata, perché l’account di test non è riuscito ad accedere. La creazione degli agenti non scrive più il livello di modello astratto come `model:` di un agente, e verify avvisa di un agente che lo fa. Il descrittore di AI Diff Reviewer passa alla v3.4.1. La release 8.1.2 cambia solo il descrittore di Dailybot, che passa alla v3.25.2 con la stessa interfaccia e 18 capacità. La release 8.1.3 fa sì che il passo di prossima azione nomini, nei requisiti di un completamento, un invariante mai valutato o valutato prima dell’inizio dell’attività, e chiarisce che il controllo di prontezza dello scheduler si limita a ordinare le attività, mentre authorize e complete sono i punti di arresto; nessuna modifica di interfaccia. La release 8.1.4 conta ogni delega aperta come una voce a sé della chiusura dovuta e porta tutti i descrittori addon alle release finali dell’ondata: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 e deepworkplan-vim v1.1.2. 8.1.5 porta i descrittori addon alle patch successive: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 e AI Diff Reviewer v3.4.4.

## Release 8.1.6: lacune di verifica chiuse

La release 8.1.6 chiude alcune lacune di verifica. `ledger.py gate` registra evidenza osservata solo per il controllo che il `gate_intent` del task dichiara per il criterio, confrontato come parole di shell; qualsiasi altro comando viene rifiutato e non si registra nulla, e la conformità fallisce per un journal che contiene già un’esecuzione del genere. Un piano v8 non viene mai segnalato come terminato finché la sua Final Review è dovuta: il `done` del passo di azione successiva porta il campo additivo `final_review` (`owed` o `recorded`), e finché la revisione resta dovuta `loop.sh` esegue l’agente una volta con un prompt di Final Review ed esce con 7 invece di segnalare il piano come completato. Un consumatore che valida questo output con una copia precedente dello schema `dwp-next-action/v1` deve aggiornare quella copia. `materialize` di un contratto v8 richiede `analysis_results/HUMAN_NOTE.md`, la richiesta testuale, e la revisione guidata è definita prima della materializzazione. Le affermazioni di portabilità indicano il proprio livello di evidenza per agente, e l’automazione di rilascio installa con la CLI skills 1.11.0, che rifiuta `--force`. La release 8.1.7 porta i descrittori degli addon a coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 e Dailybot v3.25.7. La release 8.1.8 cambia solo i pin dei descrittori: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 e devcontainer-kit v1.5.3.

## Release 8.2.0: immagini e audio, e un nuovo editor

La release 8.2.0 supporta le nuove release di quattro prodotti degli addon; nessun contratto o schema cambia. I descrittori fissano coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 e devcontainer-kit v1.6.0.

- **Immagini e audio in un piano.** Un task che indica i file da produrre può farli generare da un account Codex con `ak image` o `ak audio`, oppure chiederli a un agente peer tramite Herdr. Servono la concessione `agent_delegation` del piano e un account Codex con login tramite ChatGPT; per l’audio serve anche il plugin Sound. Il kit controlla che un file sia integro, non che l’aspetto o il suono siano buoni.
- **Turni successivi.** Finché l’attività è ancora aperta, un lead può inviare una correzione a un delegato headless con `ak run --resume`, nello stesso worktree.
- **DeepWorkPlan Vim 2** è un nuovo editor per rivedere ciò che gli agenti hanno modificato, con licenza MIT e senza plugin. Non ha il browser dei piani, la vista delle corsie né l’anteprima Markdown, quindi un agente aggiorna un’installazione della versione 1 solo dopo un sì esplicito.
- **Windows.** L’helper di herdr-peers e il suo autopilot vi funzionano in modo nativo.
- **Un avviso più chiaro.** Un prodotto `vim` o `devcontainer` installato la cui interfaccia non è supportata dal pack ora mostra il proprio avviso; prima restava in silenzio.

L’ultima versione v7 è stata la **7.12.2**.

Release dello skill installato: **8.2.0**.
