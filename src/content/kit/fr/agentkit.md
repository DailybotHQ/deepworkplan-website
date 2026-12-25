---
title: Agentkit
description: "Une commande pour chaque agent de code en terminal : un compte par profil, ak pick pour le compte le plus libre, autonomie désactivable, exécutions headless."
kind: addon
lang: fr
order: 8
---

# Addon Agentkit

Chaque agent de code en terminal a ses propres options pour reprendre une session, sa propre manière d’isoler un second compte, son propre mode headless et son propre interrupteur pour ignorer les demandes d’autorisation. **[coding-agents-kit](https://github.com/DailybotHQ/coding-agents-kit)** place une seule surface de commandes au-dessus de tous : `ak <kind> [@profile]`.

Cet addon intègre le kit dans **DWP v8** (pack `v8.2.0`) comme transport de délégation **headless**. Il est facultatif : sans lui, chaque tâche s’exécute dans la session courante, exactement comme avant. Le kit lui-même est un produit MIT qui fonctionne sans Deep Work Plan.

Deep Work Plan repose sur quatre piliers : la spécification d’abord, le dépôt est le harness, le loop engineering et l’efficacité mesurée. Les addons et les intégrations peuvent étendre le harness et la boucle ; la méthodologie fonctionne seule.

## Ce que vous apporte le kit

- **Une grammaire pour chaque CLI.** `ak claude`, `ak codex`, `ak cursor`, `ak opencode`, `ak pi`, `ak cline`, `ak grok` et `ak antigravity`, ainsi que des routes de fournisseur (Z.AI GLM, Azure OpenAI, xAI et l’API Gemini), avec les mêmes options de session : `-c` continue, `-r <id>` reprend.
- **Des profils.** `ak claude @work` exécute un second compte dans son propre répertoire personnel, séparé du premier.
- **Des exécutions headless.** `ak run <kind> -- "<prompt>"` exécute un prompt de manière non interactive et renvoie un code de sortie documenté, éventuellement sous la forme d’un unique objet JSON.
- **Images et audio.** `ak image`, `ak audio` et `ak media` permettent à n’importe quel agent ou script d’obtenir des fichiers multimédias depuis un compte Codex ([fonctionnement](#images-et-audio)).
- **Un diagnostic.** `ak doctor --json` indique quelles CLI sont installées, les profils, et les noms des clés définies — jamais leurs valeurs.
- **Des installations vérifiées.** `ak install <cli>` installe une CLI manquante depuis le canal officiel de son éditeur, dans une version épinglée, contrôlée par un sha256 épinglé ou par l’intégrité du registre npm.
- **Des noms familiers.** Deux presets d’alias, désactivés tant que vous ne les activez pas : `classic` (`claudex`, `codexx`, `cursorx`, `opencodex`, `pix`, `clinex`, `grokx`) et `providers` (`claude-glm`, `codex-azure`, `codex-xai`, `pi-glm`, …), chacun équivalant à `ak <kind>`.

## Comptes, quota et choix d’un compte

Depuis `v1.0.1`, chaque profil — y compris `@default` — est un compte indépendant dans son propre répertoire sous la racine des profils, empêchant les fuites d’état et les collisions d’identifiants. `ak profiles` les liste avec leur état de connexion et les noms de leurs clés ; `ak profiles --json` fournit la même liste aux outils (schéma `profiles-v1`). Depuis `v0.5.1`, la commande indique où se trouve réellement le jeton de Claude Code — `file`, `keychain` (macOS), `none` ou `unknown` — par simple présence, sans jamais lire le secret, et reconnaît une connexion Cursor sous Linux, dans un conteneur ou sur un hôte Linux. Depuis `v0.5.2`, `AGENTKIT_DEFAULT_PROFILE_<CLI>` désigne le compte qu’utilise un simple `ak <cli>` (un `@profile` positionnel reste prioritaire), et c’est ainsi qu’un conteneur de développement choisit le compte de l’hôte qu’il partage. Depuis `v0.5.3`, `ak codex` ajoute `--no-daemon` lorsqu’un home Codex partagé avec une autre machine consigne un daemon en arrière-plan absent de celle-ci.

`ak usage` (aussi `ak status`) liste chaque compte de chaque CLI que le kit connaît, une ligne par compte et par profil, sous sa CLI : quota en direct pour les abonnements Claude Code (fenêtres de 5 heures, hebdomadaire et par modèle), les connexions Codex via ChatGPT, les clés du forfait de code Z.AI et, depuis `v0.7.0`, les connexions Google à Antigravity sous Linux et dans les conteneurs (les fenêtres de cinq heures et hebdomadaire du panneau `/usage` propre à agy). Un compte dont le quota ne peut pas être lu garde sa ligne : `n/d` avec la façon dont il est connecté et la raison — Cursor, Grok, xAI, Azure OpenAI, une clé d’API Gemini ou une connexion Antigravity conservée dans le trousseau macOS (Keychain) — ou `no login` avec la commande qui le connecte, si bien que le tableau montre aussi quels comptes de chaque CLI sont connectés. La commande est en lecture seule : elle ne renouvelle jamais une connexion, n’affiche jamais un jeton et n’écrit jamais dans un profil. `--json` fournit la même liste aux outils (schéma `usage-v1`). Les points de terminaison d’utilisation sont internes aux fournisseurs et non officiels.

`ak pick <kind>` lit les mêmes lignes et désigne le compte qui a le plus de marge. `--count N` renvoie jusqu’à N comptes, le meilleur en premier ; `--exclude @<profile>` écarte un compte occupé ; `--model` compte la fenêtre hebdomadaire d’un modèle ; `--need 5h:40` refuse de choisir sans cette marge. `--json` fournit le schéma `pick-v1`.

```bash
ak usage                   # quota de chaque compte et profil
ak pick claude --count 3   # les trois comptes Claude qui ont le plus de marge
ak claude @work --trust-cwd  # un second compte, dossier déjà approuvé
ak profiles --json         # profiles-v1, pour les outils
ak setup verify            # des vérifications ordonnées, chacune avec sa commande de réparation
```

`--trust-cwd` (ou `AGENTKIT_TRUST_CWD=1`) approuve à l’avance le dossier dans lequel l’agent démarre, si bien que Claude Code et Codex s’ouvrent sans leur écran de confiance de dossier. `ak setup probe | verify | docker` est un assistant en lecture seule, piloté par le skill `agentkit-setup`, qui inspecte la machine, vérifie l’installation et produit une recette de conteneur épinglée par tag et vérifiée.

## Plusieurs agents, plusieurs comptes

Le skill `agentkit-orchestrate` (`ak --skill orchestrate`) apprend à un agent à répartir le travail entre plusieurs agents, comptes et fournisseurs. Depuis le kit 1.6.0, il utilise deux commandes au lieu d’une boucle manuelle : `ak run <kind> --pick --failover N` exécute un délégué headless sur le compte que désigne `ak pick` et passe à un autre compte (ou, avec `--fallback`, à un autre kind) uniquement lorsque la tentative n’a jamais démarré ou qu’une lecture d’utilisation récente montre le compte épuisé ; `ak fanout run --tasks FILE` exécute N tâches comme N couloirs, chacun dans son propre worktree git sur une nouvelle branche, et affiche un unique résultat `fanout-v1`. La porte de validation du dépôt lui-même contrôle toujours chaque résultat. `ak fanout` ne fusionne, ne pousse ni ne rebase jamais, et `ak fanout clean` conserve le travail non commité et les commits non fusionnés, sauf instruction contraire. Le kit observe, calcule et exécute ; il n’ordonnance jamais. Le coordinateur — vous, ou un agent à qui vous l’avez demandé — décide, en n’utilisant que vos propres comptes et dans le respect des conditions de chaque fournisseur.

Pour les couloirs longs et interactifs, chaque couloir tourne dans un panneau [Herdr](/kit/herdr) sur son propre compte. Le chapitre de la méthodologie [Faire tourner de nombreux agents](/methodology/06-orchestration) décrit le modèle complet : un coordinateur et ses couloirs, des comptes choisis selon leur marge, la coordination via herdr-peers, et une branche et une publication par dépôt ; [Autonomie de l’essaim](/fr/methodology/07-swarm-autonomy) ajoute les vérifications de capacité, la passation et la succession du coordinateur.

## Capacité et baux

Depuis `v0.6.0`, un agent peut demander de combien de marge dispose son propre compte, à faible coût, à chaque frontière de tâche — le signal qui permet à un essaim de passer le travail avant qu’un compte ne s’épuise ([Autonomie de l’essaim](/fr/methodology/07-swarm-autonomy)).

- **`ak capacity --self --json`** (schéma `capacity-v1`) donne le `headroom_pct` du compte en cours, sa `binding_window`, `resets_at` et un `verdict` : `ok`, `low` (25 % ou moins), `critical` (10 % ou moins, ou limité en débit) ou `unknown` (aucune source de quota : Cursor, Grok ou Antigravity sous macOS). La commande utilise l’arithmétique de `ak pick`, si bien que les deux ne divergent jamais, et lit un cache d’utilisation conservé 300 secondes (`--max-age`), si bien qu’une vérification à chaque frontière de tâche reste peu coûteuse. `--self` résout le compte que `ak` a lancé ; en dehors d’un lancement par `ak`, elle sort avec le code 3 et ne devine jamais. `ak usage` lit toujours en direct et rafraîchit le cache.
- **Seuils et exercices.** `AGENTKIT_CAPACITY_LOW` et `AGENTKIT_CAPACITY_CRITICAL` (ou `--low` et `--critical`) déplacent les seuils. `AGENTKIT_CAPACITY_CAP=@<profile>=<pct>` ne peut qu’abaisser une lecture — c’est ainsi qu’un exercice fait paraître un compte à court de marge — et ne peut jamais en faire paraître un plus riche.
- **`ak lease <kind> @<profile> --owner <addr>`** réserve un compte pour un couloir ; `ak lease release …` le libère une fois qu’un successeur a accepté la passation, et `ak lease ls` liste les baux (schéma `leases-v1`). Un profil Codex n’accepte qu’un seul bail — un rédacteur par fichier d’authentification — et seul le titulaire libère un bail. Les baux expirent et sont des enregistrements indicatifs de nombres, de noms de profils et d’adresses de panneaux, jamais un identifiant.
- **`ak pick <kind> --owner <lead>`** compte chaque bail actif, y compris ceux du titulaire : il classe les candidats selon `headroom / (1 + leases)` et ne propose jamais un compte Codex réservé, pas même à son détenteur. `--reuse @<profile>` transmet l’un des baux du titulaire, par exemple au successeur d’un couloir. Sans `--owner`, le classement est inchangé.

```bash
ak capacity --self --json                        # la marge et le verdict de cet agent
ak lease claude @work --owner local:w2:p1        # réserver un compte pour un couloir
ak pick codex --owner local:w1:p1 --count 2      # écarter les comptes réservés par d’autres
```

Le travail ne circule qu’entre les comptes que vous avez déclarés pour le plan, dans le respect des conditions de chaque fournisseur : aucun agent ne crée de compte, ne renouvelle une connexion ni ne dépense une réinitialisation Codex. Le pack Deep Work Plan lit le verdict via son propre helper et le traduit en continuer, préparer ou passer la main ; sans le kit, ou avec une version plus ancienne, la capacité est signalée comme inconnue, jamais comme ok.

## Images et audio

Depuis le kit 1.8.0, n’importe quel agent ou script peut demander des images et de l’audio à un compte Codex. Codex les génère avec sa propre connexion ; `ak` contrôle les fichiers, les place là où vous l’avez demandé et affiche leurs chemins. Codex est aujourd’hui le seul agent qui génère.

```bash
ak image -o hero.png --aspect 16:9 -- "A lighthouse at dusk, flat illustration, no text"
ak audio -o ding.mp3 --type sfx --seconds 2 -- "One soft bell, close and dry"
ak media -o cover.png -o theme.mp3 -- "A cover and a short theme for a podcast about the sea"
ak media check --json   # quels comptes peuvent générer, et ce qui manque
```

**Ce qu’il vous faut**

- Images : un compte Codex connecté via ChatGPT.
- Audio : en plus, le plugin Sound (`audiogen`), installé une fois dans chaque profil : ouvrez `ak codex @work`, puis `/plugins`, et choisissez Sound. `ak` n’installe jamais de plugin et ne se connecte jamais à votre place.
- `ffmpeg`, pour tous les formats sauf PNG et WAV.

**À quoi s’attendre**

- `ak` vérifie qu’un fichier est complet et dans le format qu’indique son nom. Il ne juge ni l’aspect ni le son : contrôlez vous-même le résultat.
- Un fichier existant n’est jamais remplacé sans `--overwrite`. `--skip-existing` conserve les fichiers valides et ne crée que ceux qui manquent.
- Chaque génération est décomptée des limites propres au compte ; rien n’est donc relancé automatiquement.
- L’agent qui génère ne peut écrire que dans un dossier de tâche privé, quelle que soit la posture de permissions.
- Une demande accepte jusqu’à 8 images, 8 fichiers de référence (`--ref`) et 180 secondes d’audio. `ak media batch FILE` exécute jusqu’à 32 tâches, 4 au maximum à la fois.
- `--new-voice` autorise l’agent à créer et à enregistrer une voix dans le compte. Sans cette option, une demande qui nécessite une nouvelle voix s’arrête avec l’état `blocked`.

Pour solliciter un agent Codex déjà ouvert dans un autre panneau, `ak media brief` rédige la demande et `ak media verify` contrôle les fichiers qu’il renvoie. Toutes les options figurent dans le [guide multimédia](https://github.com/DailybotHQ/coding-agents-kit/blob/v1.8.0/docs/media.md) du kit.

## Installation

```bash
git clone --branch v1.8.0 https://github.com/DailybotHQ/coding-agents-kit && ./coding-agents-kit/install.sh
ak doctor
```

Prérequis : `bash` sous macOS ou Linux, et `python3` 3.9 ou ultérieur ; rien d’autre. Windows utilise `install.ps1`. Épinglez `v1.8.0` : `v0.2.0` et `v0.2.1` ne sont pas prises en charge. Vérifiez une version à l’aide de son asset `SHA256SUMS`.

| Élément | Valeur |
|---|---|
| Produit | `DailybotHQ/coding-agents-kit`, tag `v1.8.0`, interface 1 |
| Clé de registre | `agentkit` dans `.dwp/config.json` |
| Transport | headless : un `ak run` par délégué dans un worktree git dédié |
| Fournit | `subagents`, `cancel_children`, `model_routing` |
| Requiert | l’octroi `agent_delegation` du contrat du plan |

**Stable depuis `v1.0.0`.** L’interface publique du kit suit le versionnage sémantique et ne change de façon incompatible que dans une nouvelle version majeure : la surface de commandes (`ak <kind> [@profile]` pour chaque type défini dans `providers.toml`, et chaque verbe avec ses options documentées), la posture de permissions, l’interface 1 (`ak doctor --json`, `ak env`, la grammaire et l’enveloppe de `ak run`), les schémas JSON (`doctor-v1`, `usage-v1`, `pick-v1`, `capacity-v1`, `leases-v1`, `profiles-v1`, `setup-probe-v1`, `setup-verify-v1`), ainsi que l’arborescence installée et les noms des variables du fichier d’environnement. `v1.0.0` ne modifie aucune commande, option, clé ni aucun schéma par rapport à `v0.7.1`.

La version 1.2.0 ajoute **`ak last`** : chaque lancement interactif enregistre son kind et son profil par répertoire de travail ; `ak last` le relance avec `-c` (y poursuit la session la plus récente) dans n'importe quel terminal, `ak last -r` ouvre le sélecteur du CLI dans ce compte, et `ak last ls` liste l'enregistrement. Un lancement dans un panneau Herdr survit aussi à un redémarrage de Herdr ou de la machine : le panneau revient via `ak --resume` dans le même compte, avec sa clé du fichier d'environnement et sa posture de permissions intacte (`AGENTKIT_HERDR_RESUME=0` le désactive).

La version 1.3.0 du kit (interface 1 inchangée) ajoute **pick-v2** : `ak pick --kinds codex,claude` classe entre les kinds, `--model-for KIND=NAME` remplace le modèle par kind, et `--json` renvoie le contrat de lancement — `launch.argv` avec `launch.permissions` (`auto` ou `ask`) et une forme `qualifies: false`. `--model` devient un flag de tête mappé sur le flag propre de chaque CLI (codex `-m`) — un changement de comportement pour les scripts qui transmettaient `--model`.

La version 1.4.0 du kit (interface 1 inchangée) ajoute **`ak update`**, invoqué uniquement par un humain : il amène un CLI à la dernière version du fournisseur avec la vérification d'`ak install` — découvre, vérifie, installe et re-épingle le `providers.toml` de ce kit de manière atomique (un `.bak` est conservé). `--take-over` remplace un symlink géré par le fournisseur, les rétrogradations sont refusées sauf si nommées, et la mise à jour ne compte que lorsque PATH résout la nouvelle version.

## À partir de coding-agents-kit 1.5.0 (interface 1)

Cette version ajoute le champ `tokens` à `ak run --json`, avec uniquement les comptages signalés par le CLI (`input`, `output`, `cache_read`, `cache_write` et `total`). Les valeurs non signalées restent `null` ; le kit ne les impute jamais. `ak usage --json` ajoute un bloc `advisory` contenant `runs`, `tokens` et `coverage`. Il est informatif et ne modifie ni les fenêtres de quota du fournisseur, ni le verdict de capacité, ni l’éligibilité dans `ak pick`.

Lorsque `--ask` ou `AGENTKIT_PERMISSIONS=ask` est actif, `ak` force désormais le mode ask explicite propre à chaque CLI ; les CLIs sans indicateur ask ne changent pas. Lorsque ce retrait est actif, `launch.argv` de pick-v2 se termine par `--ask`. herdr-peers (v2.0.2) ou ultérieur accepte cet argument final ; v2.0.1 le refuse.

## À partir de coding-agents-kit 1.5.1 (interface 1)

Une version corrective ; la forme de `ak doctor --json` ne change pas. `ak install` et `ak update` installent désormais les CLI npm avec `--include=optional`, si bien que Codex conserve son binaire natif propre à chaque plateforme. Une CLI installée doit démarrer (`--version` se termine par 0, testé sans variables de clé) ; sinon, `ak` la réinstalle une fois, puis signale une installation échouée avec l’erreur de la CLI elle-même. `ak doctor` signale une CLI trouvée qui ne démarre pas et indique la réparation.

## À partir de coding-agents-kit 1.6.0 (interface 1)

Toutes les modifications sont additives ; sans les nouvelles options, l’enveloppe de `ak run`, l’argv que reçoit chaque CLI et les codes de sortie restent inchangés.

- **`ak run --pick`** choisit lui-même son compte, avec `--failover N` (0–3), `--fallback KIND,…`, `--owner ADDR` pour un bail par tentative et `--exclude @profile`. Il ne passe à la suite que lorsque `--cwd` est un arbre de travail git laissé exactement tel qu’il était ; un échec simple ou un délai dépassé n’est jamais réessayé.
- **`ak fanout run|ls|clean`** exécute N tâches comme N couloirs parallèles, chacun dans son propre worktree, et affiche un unique résultat `fanout-v1`.
- **`ak ps [--all] [--json]`** liste les sessions interactives en cours d’exécution et le compte qu’utilise chacune (`sessions-v1`), sans interroger de fournisseur ; herdr-peers 2.4.0 le lit pour afficher les comptes et l’utilisation sur sa carte de flotte.
- **Un pool de comptes déclaré** : `--only @a,@b` ou `AGENTKIT_POOL` maintient chaque choix, basculement compris, à l’intérieur de ces profils.
- **Une politique de modèles** dans `~/.config/agentkit/models.toml` définit un modèle par défaut par kind ou par CLI, un modèle par classe de tâche (`--class reasoning|execution`), une liste de refus et une version minimale. Elle refuse avec le code de sortie 2 et ne remplace jamais par un autre modèle ; sans le fichier, rien ne change.
- `ak usage` continue d’afficher la dernière lecture connue d’un compte qu’il ne peut pas lire actuellement, estompée et datée, et ne se sert jamais de cette lecture pour choisir un compte.
- Nouveaux schémas `sessions-v1`, `fanout-v1` et `run-envelope-v1` ; clés facultatives `last_known` dans `usage-v1` et `class` dans `pick-v2`.

Le kit v1.6.2 est une version de maintenance, sans aucun changement en exécution.

## À partir de coding-agents-kit 1.7.0 (interface 1)

Une version mineure ; l’interface 1 ne change pas.

- **Qwen Code** (`ak qwen`) : des profils via `QWEN_HOME`, `--yolo` comme option d’autonomie, `--approval-mode default` sous le mode de refus, et `ak install qwen` épinglé à l’intégrité npm.
- **Modèles locaux** : `claude-local`, `codex-local`, `opencode-local`, `pi-local` et `qwen-local` dirigent chaque CLI vers un modèle servi par LM Studio (l’adresse par défaut), Ollama, llama.cpp ou vLLM. `LOCAL_LLM_MODEL` nomme le modèle, qui n’est jamais supposé, et `LOCAL_LLM_HOST` change de serveur.
- **Alias de types** (`AGENTKIT_KIND_ALIASES`) : des noms à vous pour n’importe quel type, acceptés par toutes les commandes ; un alias ne masque jamais un type ni une CLI.
- **Omarchy** : `@default` suit le compte d’abonnement qu’Omarchy a sélectionné pour Claude, Codex et Grok, et `ak doctor` affiche une section Omarchy ; `AGENTKIT_OMARCHY=0` la désactive. `ak update` ignore une CLI appartenant à un paquet de la distribution au lieu d’installer une copie que celle du système masquerait.

Le kit v1.7.1 est un correctif : les types de modèle local demandent par défaut jusqu’à 8192 jetons de sortie (`LOCAL_LLM_MAX_TOKENS`, auparavant 4096), et les skills que le kit embarque passent au pack 8.1.7, à herdr-peers 2.4.3 et à AI Diff Reviewer 3.4.5. L’interface 1 ne change pas.

## À partir de coding-agents-kit 1.8.0 (interface 1)

Une version mineure ; l’interface 1 ne change pas, car seules des clés et des options sont ajoutées.

- **Commandes multimédias** : `ak image`, `ak audio` et `ak media`, décrites dans [Images et audio](#images-et-audio), et le skill `agentkit-media` (`ak --skill media`).
- **`ak run --resume ID`** donne un tour de plus à une session headless, pour Claude, Codex, Cursor, OpenCode, Pi, Grok, Antigravity et Qwen Code. L’enveloppe d’exécution contient désormais le `session_id` à reprendre.
- **D’autres façons d’exécuter** : `--with <options> -- "<prompt>"` transmet les options propres à la CLI, `--image FILE` joint une image (Codex), `--prompt-file FILE` lit le prompt dans un fichier, et `ak <kind> --headless` est une autre façon d’écrire `ak run <kind>`.
- **Modèles** : `--model`, `--class` et la politique de modèles couvrent désormais aussi Cursor, Grok et Antigravity.

## L’autonomie par défaut, avec un retrait qui l’emporte toujours

Depuis `v0.2.0`, `ak <kind>` lance chaque agent en **autonomie** : il ajoute l’option d’autonomie propre à la CLI, conservée uniquement dans le `providers.toml` du kit. L’autonomie est destinée aux environnements jetables ou isolés, comme un conteneur de développement.

Le **retrait l’emporte toujours** : `--ask` sur une commande, ou `AGENTKIT_PERMISSIONS=ask` dans l’environnement ou dans le fichier env du kit, supprime l’option même lorsque la même commande indique `--auto`. Une session en retrait transmet le retrait aux agents qu’elle lance. Sur un hôte, activez le retrait.

L’addon n’écrit aucune option d’autonomie et ne passe jamais `--auto`. Il passe `--ask` lorsqu’un plan consigne le retrait. Un plan qui octroie `agent_delegation` sur un hôte accepte des délégués autonomes confinés à leur propre worktree, qui n’est pas un sandbox.

## Ce qu’il ajoute à un plan

Sur un plan v7 ou v8 dont le contrat octroie `agent_delegation`, `execute` peut confier une tâche `parallel_safe` à une autre CLI : il crée un worktree git dédié, y exécute `ak run` avec un délai d’expiration, et recueille le résultat dans le dossier `analysis_results/delegations/` du plan. Le résultat est une preuve `asserted` tant que l’exécuteur de portes du plan lui-même ne l’a pas observé. Annuler un délégué arrête toute son arborescence de processus.

## Agentkit ou Herdr

| Situation | Utiliser |
|---|---|
| Une tâche `parallel_safe` délimitée avec une sortie déclarée | Agentkit (headless) |
| La tâche nécessite une interaction, dure longtemps ou se trouve sur une autre machine | [Herdr](/kit/herdr) (un pair dans un panneau) |

Les deux se combinent : herdr-peers peut lancer un pair dans un panneau avec l’environnement qu’affiche `ak env <kind> @profile`. Pour de nombreux couloirs à la fois, voir [Faire tourner de nombreux agents](/methodology/06-orchestration).

herdr-peers 2.0.0 utilise cette interface pour son cerveau facultatif d’autopilot : `ak pick --kinds ... --json` renvoie le contrat de lancement pick-v2 ; Herdr le vérifie, exige `launch.permissions: ask`, puis lance le `launch.argv` renvoyé. Le cerveau ne peut activer ni l’autonomie ni les options de bypass. `ak update` reste lancé par un humain ; le cerveau ne met jamais à jour les CLI.

## Notes

Facultatif et jamais requis. Les valeurs des clés d’API ne sont jamais affichées, journalisées ni écrites dans un fichier de configuration ; l’exception documentée est Cline, qui reçoit sa clé sur la ligne de commande. L’extraction des résultats pour OpenCode, Pi, Cline et Grok est construite à partir de la documentation des éditeurs et n’a pas encore été éprouvée sur des comptes réels ; une sortie inconnue se rabat sur le texte brut.
