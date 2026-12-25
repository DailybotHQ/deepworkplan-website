---
title: "DWP v8 : spec-first, boucle fermée"
description: "Deep Work Plan v8 réunit des plans spec-first, le dépôt comme harness, Loop engineering et une efficacité mesurée ; la boucle termine les plans approuvés."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: fr
order: 0
featured: true
sourceLabel: "Version du skill 8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Version du skill v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Version du skill v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Version du skill v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Version du skill v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Version du skill v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Version du skill v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Version du skill v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Version du skill v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Version du skill v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Version du skill v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Version du skill v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Version du skill v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Version du skill v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (normatif, v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering dans le lecteur de spécification"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "Schéma plan-contract/v8"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "Schéma journal-event/v8"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "Schéma plan-snapshot/v8"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "Écriture de la file des plans (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Version du skill 7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Version du skill 7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Version du skill 7.12.2"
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

Deep Work Plan v8 réunit quatre idées : le développement spec-first, le dépôt comme harness de l’agent, Loop engineering et l’efficacité mesurée. Sa phrase de travail est : « Spec-first, loop-closed : le dépôt est le harness et le plan avance de lui-même jusqu’à son terme. »

## Les quatre piliers

1. **Spec-first.** Le plan et sa spécification sont la source de vérité durable, avec des critères d’acceptation et des contrôles de validation explicites.
2. **Le dépôt est le harness.** Le contexte, les outils, les règles de contrôle et l’état reprenable vivent avec le code, afin que différents agents travaillent depuis le même dépôt.
3. **Loop engineering.** Un plan approuvé peut suivre son cycle de vie consigné jusqu’à son achèvement.
4. **Efficacité mesurée.** L’efficacité s’exprime en octets d’instructions par flux, avec un parcours de mesure publié ; aucun pourcentage de tokens n’est déduit.

## Ce que signifie Loop engineering

Le plan enregistre un responsable et une succession ordonnée. Une personne démarre le daemon Herdr facultatif avec `herdr-peers autopilot --loop` ; ses relances demandent au responsable de continuer sans accorder de nouvelle autorité. Si le responsable n’est plus disponible, le cycle peut demander à un successeur inscrit de prendre le relais. Les événements du plan peuvent parvenir au notificateur Dailybot du pack et la vue de flotte affiche les agents et les plans sur les machines activées. La personne reste responsable du démarrage du daemon ; l’addon Herdr est facultatif.

## Versions qui fournissent les mécanismes

Le renforcement du pack v7.11.0 et les versions v7.12.x d’enregistrement des plans et de notification fournissent les mécanismes côté plan. herdr-peers v1.3.x ajoute le cycle, les rapports et la vue de flotte ; v2.0.0 ajoute le brain du protocole 2 et le consommateur de file. coding-agents-kit v1.3.0 fournit le contrat de lancement pick-v2 et v1.4.0 ajoute l’outil de mise à jour vérifié. herdr-peers v2.1.0 lit les bloqueurs structurés de v8, et coding-agents-kit v1.5.0 ajoute la mesure des tokens uniquement lorsqu’ils sont rapportés. Les descripteurs d’addons du pack 8.0.0 fixent herdr-peers v2.1.0, coding-agents-kit v1.5.0 et devcontainer-kit v1.3.0. Les versions étiquetées sont liées ci-dessus. Le pack fonctionne sans ces addons facultatifs.

## Le contrat v8

La version 8.0.0 implémente le standard DWP 8.0.0. Les nouveaux plans sont créés avec `plan-contract/v8` ; les plans v7, v6 et v5 conservent leur génération enregistrée et ne migrent qu’avec `refine migrate` explicite. Les plans v8 conservent la ligne `plan-manifest/v7`, et `journal-event/v7` reste pris en charge pour les plans existants. La source normative est `LOOP_ENGINEERING.md`, accompagnée de trois schémas publiés.

- **Le bloc `autonomy`.** Bloc facultatif et fermé de `plan-contract/v8` qui enregistre l’autorité de boucle du plan : `stall_budget` (1–10, valeur par défaut 3), panneaux `promptable` (par défaut : responsable uniquement), cibles `notify` (par défaut : aucune), `brain` (par défaut : `false`) et `queue` (`prompt-lead`, `launch` ou `none`, par défaut `none`). En l’absence du bloc, toutes les valeurs par défaut s’appliquent et la personne reste chargée de résoudre.
- **Bloqueurs structurés.** Un bloqueur est un événement `blocker` de `journal-event/v8`, créé et résolu uniquement via l’utilitaire du ledger, avec une tâche, une raison, une ligne `needs`, une classe obligatoire C1 à C7 et un resolver facultatif. `resolver: lead` est refusé pour C1, C2, C5 et C6 ; le cycle ne demande au responsable de résoudre qu’un bloqueur que le plan a lui-même marqué `resolver: lead`. `state.json` devient `plan-snapshot/v8`, avec le bloqueur actif et un état `blocked` dérivé ; `PROGRESS.md` commence par un en-tête de quatre lignes : objectif, tâche actuelle, prochaine action et besoins.
- **La file des plans.** `.dwp/queue.json` (`dwp-queue-v1`) est écrite uniquement par `shared/queue.py` du pack ou par une personne ; `create` ajoute un plan après approbation et le daemon Herdr ne fait que lire la file. Elle contient au plus 64 plans et en exécute un à la fois par dépôt, sauf si le plan définit `parallel: true`. Une file endommagée n’interrompt jamais le cycle de vie.

## Version 8.1.0 : boucles de l’hôte

La version 8.1.0 est additive. Un plan s’exécute désormais jusqu’à son terme dans la boucle propre d’un seul agent : `/loop` de Claude Code, `/goal` de Codex, ou toute CLI headless via `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Chaque tour exécute l’étape de prochaine action (`dwp-next-action/v1`), qui nomme exactement une action et se termine par `loop: continue` ou `loop: stop` ; la règle d’enlisement consigne un bloqueur au lieu de tourner à vide. Un daemon lit les plans via `dwp-plan-status/v1`, et `plan-contract/v8` gagne les champs facultatifs `tasks[].routing`, `autonomy.appointment` et `autonomy.successor_kinds`. Mesuré : un plan de deux tâches est allé jusqu’à son terme via `loop.sh` avec `claude -p` en 34 s et avec `codex exec` en 2 min 25 s ; les sessions interactives `/loop` et `/goal` n’ont pas été mesurées. Les descripteurs d’addons fixent herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 et Dailybot v3.25.1.

## Version 8.1.1 : correctifs de la boucle sans surveillance

La version 8.1.1 est un correctif issu d’un audit indépendant des surfaces de boucle. Un plan v8 ne se lit plus comme achevé tant que sa clôture sous garde reste due ; `plan_status` et `next_action` partagent un même contrôle d’achèvement. Un enlisement est désormais mesuré par une empreinte de progrès, exposée comme le champ additif `progress` de `dwp-next-action/v1`, de sorte que les refus et les exécutions de contrôle de validation en échec ne ressemblent plus à un progrès. Hors de Herdr, chaque exécution de `loop.sh` reçoit une identité de session, pour que l’exécution suivante puisse accepter une passation, et le budget d’inactivité de la boucle prend par défaut la valeur `autonomy.stall_budget` du plan. Des exécutions headless menées à leur terme ont été vérifiées avec `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` et `agy -p` d’Antigravity ; aucune exécution avec la CLI Gemini n’est revendiquée, parce que le compte de test n’a pas pu se connecter. La création d’agents n’écrit plus le niveau abstrait comme `model:` d’un agent, et verify signale un agent qui le fait. Le descripteur d’AI Diff Reviewer passe à la v3.4.1. La version 8.1.2 ne change que le descripteur de Dailybot, qui passe à la v3.25.2 avec la même interface et 18 capacités. La version 8.1.3 fait nommer par l’étape de prochaine action, dans les besoins d’un achèvement, un invariant qui n’a jamais été évalué ou qui l’a été avant le début de la tâche, et précise que le contrôle de disponibilité de l’ordonnanceur ne fait que classer les tâches, tandis que authorize et complete sont les points d’arrêt ; aucun changement d’interface. La version 8.1.4 compte chaque délégation ouverte comme un élément à part entière de la clôture due et fait passer tous les descripteurs d’addons aux versions finales de la vague : herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 et deepworkplan-vim v1.1.2. 8.1.5 fait passer les descripteurs d’addons aux correctifs suivants : coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 et AI Diff Reviewer v3.4.4.

## Version 8.1.6 : lacunes de vérification comblées

La version 8.1.6 comble des lacunes de vérification. `ledger.py gate` n’enregistre une preuve observée que pour la vérification que le `gate_intent` de la tâche déclare pour le critère, comparée mot à mot comme en shell ; toute autre commande est refusée et rien n’est enregistré, et la conformité échoue pour un journal qui contient déjà une telle exécution. Un plan v8 n’est jamais signalé comme terminé tant que sa Final Review reste due : le `done` de l’étape d’action suivante porte le champ additif `final_review` (`owed` ou `recorded`), et tant que la revue reste due, `loop.sh` lance une fois l’agent avec un prompt de Final Review et sort avec le code 7 au lieu de signaler le plan comme achevé. Un consommateur qui valide cette sortie avec une copie antérieure du schéma `dwp-next-action/v1` doit rafraîchir cette copie. `materialize` d’un contrat v8 exige `analysis_results/HUMAN_NOTE.md`, la demande mot pour mot, et la revue guidée est définie avant la matérialisation. Les affirmations de portabilité indiquent leur niveau de preuve par agent, et l’automatisation des publications installe avec la CLI skills 1.11.0, qui refuse `--force`. La version 8.1.7 fait passer les descripteurs d’addons à coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 et Dailybot v3.25.7. La version 8.1.8 ne modifie que les versions épinglées des descripteurs : herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 et devcontainer-kit v1.5.3.

## Version 8.2.0 : images et audio, et un nouvel éditeur

La version 8.2.0 prend en charge les nouvelles versions de quatre produits d’addons ; aucun contrat ni schéma ne change. Les descripteurs épinglent coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 et devcontainer-kit v1.6.0.

- **Images et audio dans un plan.** Une tâche qui nomme les fichiers à produire peut les faire générer par un compte Codex avec `ak image` ou `ak audio`, ou les demander à un agent pair via Herdr. Il lui faut l’octroi `agent_delegation` du plan et un compte Codex connecté avec ChatGPT ; l’audio nécessite aussi le plugin Sound. Le kit vérifie qu’un fichier est complet, pas que son aspect ou son rendu sonore est bon.
- **Tours de suivi.** Tant que la tâche est encore ouverte, un coordinateur peut envoyer une correction à un délégué headless avec `ak run --resume`, dans le même worktree.
- **DeepWorkPlan Vim 2** est un nouvel éditeur pour examiner ce que les agents ont changé, sous licence MIT et sans extensions. Il n’a ni navigateur de plans, ni vue des couloirs, ni aperçu Markdown : un agent ne met donc à niveau une installation de la version 1 qu’après un oui explicite.
- **Windows.** Le helper herdr-peers et son autopilot y fonctionnent nativement.
- **Un avertissement plus clair.** Un produit `vim` ou `devcontainer` installé dont le pack ne prend pas en charge l’interface affiche désormais son avertissement ; auparavant, il restait silencieux.

La dernière version v7 était la **7.12.2**.

Version du skill installé : **8.2.0**.
