# Ecosystem context

This repository has two roles:

1. **The site.** It builds and publishes [deepworkplan.com](https://deepworkplan.com):
   the methodology, the readable specification, the kit catalog, the
   `/quickstart` page and the machine-executable `/init.md`.
2. **The ecosystem hub.** It coordinates work across the public DeepWorkPlan
   repositories, cloned under `repositories/` by `scripts/repositories.sh`
   (index: `repositories/README.md`, data:
   `repositories/manifest.json`). It plans
   cross-repository work as orchestrator Deep Work Plans and verifies that what
   the site says matches what each repository released.

The hub follows the DeepWorkPlan **orchestrator hub** archetype
(`.agents/skills/deepworkplan/spec/ARCHETYPES.md` §3). The site toolchain never
reads `repositories/` (pinned by `tests/unit/lib/hub-isolation.test.ts`).

## Posture

> **Dated snapshot:** This table records the pins in the checked-out source when it
> was last updated (2026-12-17). Use
> `src/lib/ecosystem-pins.ts` and `/init.md` for the committed installation
> state. This page is not a substitute for those pin surfaces.

Versions are the release each surface pins today; the site may only claim a
released tag (`tests/unit/lib/install-surface-pins.test.ts` guards the
deepworkplan-skill pins). The pins last moved on 2026-12-24, with the media and editor release wave: pack `v8.2.0`
(DWP standard 8.0.0; 8.1.0 adds host loops — the read-only plan status
surface `dwp-plan-status/v1` and the `dwp-next-action/v1` step — and
8.1.1 closes the gaps an unattended loop could hit (guarded completion,
a progress fingerprint for stalls, handoffs outside Herdr), 8.1.2
moves the Dailybot descriptor to 3.25.2, 8.1.3 makes next-action name
unevaluated or stale invariants, and 8.1.4 counts each open delegation as
its own owed closure item and moves every addon descriptor to the wave's
final releases, 8.1.5 moves them to the follow-up patches, 8.1.6 closes
verification gaps (gate evidence bound to the contract's declared check, a
v8 plan never reported finished while its Final Review is owed, the guided
review defined before materialize, portability claims stated with their
evidence level) and installs with the skills CLI 1.11.0 without `--force`,
8.1.7 moves the agentkit, devcontainer and Dailybot descriptors, and 8.1.8
moves the herdr, AI Diff Reviewer, agentkit and devcontainer descriptors to
the follow-up releases (descriptor pins only); 8.2.0 supports the media
commands of coding-agents-kit 1.8.0, media asks through herdr-peers 2.6.0 and
DeepWorkPlan Vim 2 (interface 2), and warns when an installed addon product
has an unsupported interface, with no contract or schema change; new plans default to `plan-contract/v8`, with the
`autonomy` block, structured blockers in `journal-event/v8` and
`plan-snapshot/v8`, and the `dwp-queue-v1` plan queue written by
`shared/queue.py`; v7, v6 and v5 plans keep their recorded generation; the
7.x line ended at 7.12.2),
herdr-peers `v2.6.0` (1.1.0 adds native debates, 1.2.x adds autopilot, an
optional daemon only a human starts; 1.3.0 adds the loop — `autopilot
--loop` keeps every open plan running to its end on every machine — plus
the fleet UI and the read-only `plans`/`fleet` verbs; 2.0.0 moves the
wire to protocol 2 — lead appointment on the human's explicit word,
the autopilot brain, the plan queue; 2.0.2 accepts the trailing `--ask` of
an ask-mode pick-v2 launch; 2.1.0 adds the fleet UI views, denies
permissions the daemon cannot accept and reads the v8 blockers; 2.2.0 adds
revive, `autopilot --loop --revive`; 2.2.1 refuses to start revive without
coding-agents-kit 1.3.0 or later; 2.3.0 adds `autopilot start --resume` and
`autopilot resume`, so a human-started autopilot survives a restart, and
moves the official Herdr skill pin to v0.9.5; 2.4.0 shows each agent's
account and usage from `ak ps`, lists pending plans with no lead record in
`plans --json`, `fleet` and `fleet ui`, and adds the opt-in start options
`--handoff` and `--adopt`; 2.4.1 and 2.4.2 change no shipped behaviour;
2.4.3 stops the autopilot's prose nudge from claiming the developer's
approval, with the protocol unchanged; 2.5.0 runs natively on Windows, the
autopilot daemon included; 2.5.1 leaves another daemon's brain alone; 2.6.0
adds media asks — a peer, today only Codex, is asked for images or audio and
the files travel on disk — and counts local models as their own provider in
`debate panel`; protocol 2 unchanged),
coding-agents-kit `v1.8.0` (pick-v2: `ak pick --kinds` with per-kind model
override and `--json` launch contracts; `--model` as a head flag; `ak
last`, and Herdr pane restore through `ak`; 1.4.0 adds `ak update`, the
verified vendor updater, human-invoked only; 1.5.0 adds reported-only token
metering and forces each CLI's ask mode under the opt-out; 1.5.1 keeps npm
CLIs' native platform binaries and fails an install whose CLI cannot start; 1.6.0 adds `ak run --pick`
with `--failover`, `ak fanout run|ls|clean`, `ak ps` (`sessions-v1`), a
declared account pool, a model policy with `--class`, and the
`run-envelope-v1` schema; 1.6.1 and 1.6.2 change no runtime; 1.7.0 adds
Omarchy support, Qwen Code and kinds for a local model server (LM Studio,
Ollama, llama.cpp, vLLM); 1.7.1 raises the local kinds' default output
limit from 4096 to 8192 tokens and vendors pack 8.1.7, herdr-peers 2.4.3
and AI Diff Reviewer 3.4.5; 1.8.0 adds `ak image`, `ak audio` and `ak media`
(files generated by a Codex account and checked by `ak`; Codex is the only
generator), `ak run --resume` and `session_id` in the run envelope; interface 1
unchanged),
deepworkplan-vim `v2.0.1` (2.0.0 is a new editor written from scratch: MIT, no
plugins, no plan views, interface 2; an unedited version 1 is updated in place),
ai-diff-reviewer `v3.4.5` and agent-skill `v3.25.7`, with the pack, the
reviewer and the Dailybot skill vendored at those tags. The pack `v8.2.0`
addon descriptors record herdr-peers 2.6.0, coding-agents-kit 1.8.0,
devcontainer-kit 1.6.0, deepworkplan-vim 2.0.1, Dailybot 3.25.7 and AI Diff
Reviewer 3.4.5, exactly the releases the site pins; the agentkit descriptor
covers 1.8.x (media files and `ak run --resume`, besides Omarchy, `qwen`, the
`*-local` kinds and `AGENTKIT_KIND_ALIASES`),
and the devcontainer descriptor claims neither `qwen` nor the `*-local`
kinds; deepworkplan-vim
1.1.2 (the vim repository's own development tooling moves to pack 8.1.0, the release current when it shipped; no protocol, runtime or editor change), and `v1.1.3` moves that tooling to pack 8.1.4, herdr-peers 2.4.2, AI Diff Reviewer 3.4.2 and Dailybot 3.25.2 (no editor surface change; interface 1); `v1.1.4` moves it to AI Diff Reviewer 3.4.3 and Dailybot 3.25.6. devcontainer-kit 1.4.0 (interface 2 unchanged; 1.3.0 added the opt-in
`[compose] container_only` key) bakes herdr-peers 2.1.0, coding-agents-kit
1.5.0 and deepworkplan-vim 1.1.0 into its image and dogfoods pack 8.0.1; `v1.4.1`
moves the image to herdr-peers 2.2.0 and dogfoods pack 8.0.2; 1.4.2 moves
the `node-24` image to Node 24.22.3 and keeps herdr-peers' state on the state
volume; `v1.4.3` moves the image to Herdr 0.9.5 and herdr-peers 2.2.1; `v1.4.4` moves the agents layer to coding-agents-kit 1.5.1 and the Dailybot CLI to 3.29.2; `v1.5.0` (interface 2 unchanged) moves the image to herdr-peers 2.4.1, coding-agents-kit 1.6.1, deepworkplan-vim 1.1.2 and the Dailybot CLI 3.29.6, keeps Herdr 0.9.5, and dogfoods pack 8.1.2; `v1.5.1` moves the Dailybot CLI to 3.31.2 (enough for the Dailybot skill's Messenger sub-skill) and the image to herdr-peers 2.4.2, and dogfoods pack 8.1.4. `v1.5.2` moves coding-agents-kit to 1.6.2, deepworkplan-vim to 1.1.4 and the Dailybot CLI to 3.31.4, and dogfoods pack 8.1.5 (no change to what a container does). `v1.5.3` moves the image to coding-agents-kit 1.7.1 and herdr-peers 2.4.3 and dogfoods pack 8.1.7 and AI Diff Reviewer 3.4.5; its `agents` layer does not expose coding-agents-kit's new `qwen` or `*-local` kinds, and interface 2, Herdr 0.9.5, DeepWorkPlan Vim 1.1.4 and the Dailybot CLI pin are unchanged. After the wave, the Dailybot CLI moved to 3.31.3 (the `status --auth` paywall fix and the hardened sign-in documentation) and 3.31.4 (scope and guest gates count as accepted credentials, and `agent configure` shares the credential set); the site pins no CLI release, and the pinned devcontainer-kit 1.5.3 image bakes 3.31.4. AI Diff Reviewer 3.4.4 follows with no runtime or `action.yml` change; it re-vendors the latest Dailybot skill (3.25.6). Dailybot agent-skill 3.25.7 moves that repository's contributor tooling to the DeepWorkPlan 8.1.5 ecosystem; the shipped skill is unchanged. devcontainer-kit `v1.6.0` moves the image to DeepWorkPlan Vim 2.0.1, coding-agents-kit 1.8.0 and herdr-peers 2.6.0; interface 2, Herdr 0.9.5, the `dck` commands and `dck.toml` are unchanged.

| Repository | Role | Visibility | Released tag the site pins | Where the site makes the claim | Consumed by this repo as |
|------------|------|------------|----------------------------|--------------------------------|--------------------------|
| deepworkplan-skill | Pack (source of truth for the methodology, spec and kit) | Public | `v8.2.0` | `/init.md`, `/quickstart`, kit pages, spec reader | Vendored skill `.agents/skills/deepworkplan/` (repo-adapted, refreshed only by a reviewed change) |
| ai-diff-reviewer | Required local review: reviews a change set locally and in CI; every Final Review runs it | Public | `v3.4.5` | `/kit/ai-diff-reviewer`, `/init.md` | Vendored skill (auto-refreshed on every site release) and the CI self-review action |
| agent-skill | Addon (dailybot): progress reports, check-ins, chat and more | Public | `v3.25.7` | `/kit/dailybot` | Vendored `dailybot` skill (auto-refreshed on every site release); **also owned by the Dailybot hub** |
| cli | Consumer: the Dailybot CLI | Public | auto-release on merge | — | Reference production consumer of the full DWP stack (pack, every addon, dck container); **also owned by the Dailybot hub** |
| devcontainer-kit | Addon (devcontainer): a reproducible dev container per repository, wired to Herdr and the host's accounts | Public | `v1.6.0` | `/kit/devcontainer`, `/init.md` | Documented only |
| coding-agents-kit | Addon (agentkit): one `ak` command for every coding agent — accounts, quota, `ak pick`, headless runs | Public | `v1.8.0` | `/kit/agentkit`, `/init.md` | Documented only |
| deepworkplan-vim | Addon (vim): the terminal editor to review what agents changed — explorer, finder, side-by-side git diff | Public | `v2.0.1` (the product page, the kit plate, `/init.md` and the installer mirror) | `/init.md`, the kit plate and `/kit/vim` | Documented and served (installer mirror) |
| herdr-peers | Addon (herdr): ask an agent in another Herdr pane, on any machine, and get one authorized reply | Public | `v2.6.0` | `/kit/herdr`, `/init.md` | Vendored skill `.agents/skills/herdr-peers/` (pinned; moves only with the site's pin) |

## Stable interfaces (1.0)

The products move from 0.x to **1.0.0** once their public interface is stable:
from then on an incompatible change ships only in a new major version, and
additions arrive in minor versions. herdr-peers `v2.6.0` (CLI verbs, exit
codes, protocol 2, the `lanes-v1` and `lead-v1` contracts),
coding-agents-kit `v1.8.0` (the `ak` command surface, interface 1, the JSON
schemas), deepworkplan-vim `v2.0.1` (installer, addon surface, editor
commands, `dwpvim.json`, keybindings) and devcontainer-kit `v1.6.0` (the `dck`
verbs, flags and exit codes, the `dck.toml`, host-profile and doctor schemas,
interface 2, the render contract) are released; each 1.0.0 changes no
behavior from its last 0.x release beyond what its CHANGELOG lists. The pack,
ai-diff-reviewer, agent-skill and cli were already past 1.0 and keep their
lines. The site names a 1.0.0 only after its tag exists, and moves each pin
with its verified `SHA256SUMS` digest (`src/lib/ecosystem-pins.ts`).

## Pack, addons and site claims

- **The pack is the source of truth.** The specification, kit, onboarding and
  plan contract are defined in `deepworkplan-skill`. The site explains and
  links them; it never defines methodology the pack does not ship. A site
  change that contradicts the vendored pack is a defect in the site.
- **Addons declare their contract with the pack.** Each addon documents the
  pack version it targets in its own repository. The kit page for an addon
  describes the released tag only, and its install line pins that tag.
- **Claims follow releases.** The site never names an unreleased version, an
  unpinned install line or a default-branch install for a released product.
  Pre-releases appear only in an explicitly labelled pre-release block.

## Release order

Cross-repository changes release bottom-up, so every surface only points at
something that already exists:

1. **deepworkplan-skill** (the pack) — tag, release assets and `SHA256SUMS`.
2. **Addons** that adopt the new pack (ai-diff-reviewer, agent-skill,
   devcontainer-kit, coding-agents-kit, deepworkplan-vim, herdr-peers) — each
   in its own repository, in any order unless one depends on another.
3. **This site last** — vendor the released pack (reviewed change), point every
   install and adoption surface at the released tags, merge to `main`; the
   release workflow then refreshes the two auto-refreshed addon skills and
   publishes.

An orchestrator plan in this hub sequences those steps; see
[Cross-project standards](CROSS_PROJECT_STANDARDS.md#orchestrator-plans).
With coding-agents-kit `v1.8.0` and herdr-peers `v2.6.0` its lanes hand work on
before an account runs out and the leadership survives the lead
([Swarm autonomy](https://deepworkplan.com/methodology/07-swarm-autonomy)).

## Hub boundaries

- The hub **never commits code for another repository**. Work for
  `repositories/<name>` is branched, committed, pushed and reviewed inside that
  clone, under that repository's own `AGENTS.md`.
- The hub tracks only its own site, docs, coordination files,
  `repositories/README.md` and `repositories/manifest.json`. Clones and their
  `.dwp/` plan history stay git-ignored.
- **Only public repositories** belong in the manifest, and nothing private
  (internal names, personal paths, secrets) enters a tracked file
  (`scripts/check-public-hygiene.sh`, CI job `public hygiene`).
- **agent-skill is shared** with the Dailybot hub: pull before editing, never
  leave unpushed work in the clone.
- The sync script never deletes, never touches a dirty tree or a feature
  branch, and never rewrites a remote; cleaning up a clone is a manual,
  literal-path decision by the developer.
