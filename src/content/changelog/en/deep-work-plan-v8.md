---
title: "DWP v8: spec-first, loop-closed"
description: "Deep Work Plan v8 joins spec-first plans, a repository harness, loop engineering and measured efficiency; the loop runs approved plans to completion."
date: 2026-11-16
version: "v8 · Loop engineering"
kind: release
lang: en
order: 0
featured: true
sourceLabel: "Skill release v8.0.0"
sourceUrl: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
sourceLinks:
  - label: "Skill release v8.0.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.0"
  - label: "Skill release v8.0.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.1"
  - label: "Skill release v8.0.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.0.6"
  - label: "Skill release v8.1.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.0"
  - label: "Skill release v8.1.1"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.1"
  - label: "Skill release v8.1.2"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.2"
  - label: "Skill release v8.1.3"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.3"
  - label: "Skill release v8.1.4"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.4"
  - label: "Skill release v8.1.5"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.5"
  - label: "Skill release v8.1.6"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.6"
  - label: "Skill release v8.1.7"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.7"
  - label: "Skill release v8.1.8"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.1.8"
  - label: "Skill release v8.2.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v8.2.0"
  - label: "LOOP_ENGINEERING.md (normative, v8)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/spec/LOOP_ENGINEERING.md"
  - label: "Loop engineering in the specification reader"
    url: "https://deepworkplan.com/spec/loop-engineering"
  - label: "plan-contract/v8 schema"
    url: "https://deepworkplan.com/schema/plan-contract/v8.json"
  - label: "journal-event/v8 schema"
    url: "https://deepworkplan.com/schema/journal-event/v8.json"
  - label: "plan-snapshot/v8 schema"
    url: "https://deepworkplan.com/schema/plan-snapshot/v8.json"
  - label: "The plan queue writer (shared/queue.py)"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/blob/v8.0.0/skills/deepworkplan/shared/queue.py"
  - label: "Skill release v7.11.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.11.0"
  - label: "Skill release v7.12.0"
    url: "https://github.com/DailybotHQ/deepworkplan-skill/releases/tag/v7.12.0"
  - label: "Skill release v7.12.2"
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

Deep Work Plan v8 brings four ideas together: spec-first development, the repository as the agent harness, loop engineering, and measured efficiency. Its working sentence is: “Spec-first, loop-closed: the repository is the harness and the plan runs itself to done.”

## The four pillars

1. **Spec-first.** The plan and its specification are the durable source of truth, with explicit acceptance criteria and validation gates.
2. **The repository is the harness.** Context, tools, control rules, and resumable state live with the code, so different agents can work from the same repository.
3. **Loop engineering.** An approved plan can keep moving through its recorded lifecycle until it is done.
4. **Measured efficiency.** Efficiency is reported in instruction bytes per flow, with a published measurement path; no token percentages are inferred.

## What loop engineering means

The plan registers a lead and an ordered succession. A human starts the optional Herdr daemon with `herdr-peers autopilot --loop`; its nudges ask a lead to continue without granting new authority. If a lead is gone, the loop can ask a listed successor to take over. Plan events can reach the pack's Dailybot notifier, and the fleet view shows agents and plans across enabled machines. The human remains responsible for starting the daemon, and the Herdr addon is optional.

## Releases carrying the machinery

The pack's v7.11.0 hardening and v7.12.x plan registration and notifier releases provide the plan-side machinery. herdr-peers v1.3.x adds the loop, reporting, and fleet view; v2.0.0 adds the protocol-2 brain and queue consumer. coding-agents-kit v1.3.0 provides the pick-v2 launch contract, while v1.4.0 adds the verified vendor updater. herdr-peers v2.1.0 reads the v8 structured blockers, and coding-agents-kit v1.5.0 adds reported-only token metering; the pack 8.0.0 addon descriptors pin herdr-peers v2.1.0, coding-agents-kit v1.5.0 and devcontainer-kit v1.3.0. These releases are tagged and linked above. The pack works without these optional addons.

## The v8 contract

Release 8.0.0 implements DWP standard 8.0.0. New plans are created on `plan-contract/v8`; v7, v6 and v5 plans keep their recorded generation and move only through an explicit `refine migrate`. v8 plans keep the `plan-manifest/v7` line, and `journal-event/v7` stays supported for existing plans. The normative source is `LOOP_ENGINEERING.md`, with three published schemas.

- **The `autonomy` block.** An optional, closed block in `plan-contract/v8` records the plan's loop authority: `stall_budget` (1–10, default 3), `promptable` panes (default: the lead only), `notify` targets (default: none), `brain` (default: `false`) and `queue` (`prompt-lead`, `launch` or `none`, default `none`). An absent block means every default, and the human stays the resolver.
- **Structured blockers.** A blocker is a `blocker` event of `journal-event/v8`, raised and resolved only through the ledger helper, with a task, a reason, one line of `needs`, a required class from C1 to C7 and an optional resolver. `resolver: lead` is refused for C1, C2, C5 and C6, and the loop asks a lead to resolve only a blocker the plan itself marked `resolver: lead`. `state.json` becomes `plan-snapshot/v8`, with the active blocker and a derived `blocked` status, and `PROGRESS.md` opens with a four-line header: goal, current task, next action and needs.
- **The plan queue.** `.dwp/queue.json` (`dwp-queue-v1`) is written only by the pack's `shared/queue.py` or a human; create appends a plan on approval, and the Herdr daemon only reads it. A queue holds at most 64 plans, runs one plan at a time per repository unless it sets `parallel: true`, and a damaged queue never breaks the lifecycle.

## Release 8.1.0: host loops

Release 8.1.0 is additive. A plan now runs to done inside one agent's own loop: Claude Code `/loop`, Codex `/goal`, or any headless CLI through `shared/loop.sh` (`claude -p`, `codex exec`, `gemini -p`, `cursor-agent -p`, `ak run`). Every turn runs the next-action step (`dwp-next-action/v1`), which names exactly one action and ends with `loop: continue` or `loop: stop`; the stall rule records a blocker instead of spinning. A daemon reads plans through `dwp-plan-status/v1`, and `plan-contract/v8` gains optional `tasks[].routing`, `autonomy.appointment` and `autonomy.successor_kinds`. Measured: a two-task plan ran to done through `loop.sh` with `claude -p` in 34 s and with `codex exec` in 2 min 25 s; interactive `/loop` and `/goal` sessions were not measured. The addon descriptors pin herdr-peers v2.4.0, coding-agents-kit v1.6.0, devcontainer-kit v1.4.4, deepworkplan-vim v1.1.1, AI Diff Reviewer v3.4.0 and Dailybot v3.25.1.

## Release 8.1.1: unattended-loop fixes

Release 8.1.1 is a patch from an independent audit of the loop surfaces. A v8 plan no longer reads as completed while its guarded closure is still owed; `plan_status` and `next_action` share one completion check. A stall is now measured by a progress fingerprint, exposed as the additive `progress` field of `dwp-next-action/v1`, so refusals and failing gate runs no longer look like progress. Outside Herdr each `loop.sh` run gets a session identity, so the next run can accept a handoff, and the loop's idle budget defaults to the plan's `autonomy.stall_budget`. Headless runs to done were verified with `claude -p`, `codex exec`, `cursor-agent -p`, `ak run claude --pick` and Antigravity's `agy -p`; a Gemini CLI run is not claimed, because the test account could not sign in. Agent authoring no longer writes the abstract tier as an agent's `model:`, and verify warns about an agent that does. The AI Diff Reviewer descriptor moves to v3.4.1. Release 8.1.2 changes only the Dailybot descriptor, which moves to v3.25.2 with the same interface and 18 capabilities. Release 8.1.3 makes the next-action step name, in a completion's needs, an invariant that was never evaluated or was evaluated before the task started, and states that the scheduler's ready check only ranks tasks while authorize and complete are the stops; no interface changes. Release 8.1.4 counts each open delegation as its own owed closure item and moves every addon descriptor to the wave's final releases: herdr-peers v2.4.2, coding-agents-kit v1.6.1, devcontainer-kit v1.5.0 and deepworkplan-vim v1.1.2. 8.1.5 moves the addon descriptors to the follow-up patches: coding-agents-kit v1.6.2, devcontainer-kit v1.5.1, deepworkplan-vim v1.1.4, Dailybot v3.25.6 and AI Diff Reviewer v3.4.4.

## Release 8.1.6: verification gaps closed

Release 8.1.6 closes verification gaps. `ledger.py gate` records observed evidence only for the check the task's `gate_intent` declares for the criterion, compared as shell words; any other command is refused and nothing is recorded, and conformance fails a journal that already holds such a run. A v8 plan is never reported finished while its Final Review is owed: the next-action step's `done` carries the additive `final_review` field (`owed` or `recorded`), and while the review is still owed `loop.sh` runs the agent once with a Final Review prompt and exits 7 instead of reporting the plan complete. A consumer that validates this output against an earlier copy of the `dwp-next-action/v1` schema must refresh that copy. `materialize` of a v8 contract requires `analysis_results/HUMAN_NOTE.md`, the verbatim request, and the guided review is defined before materialization. The portability claims state their evidence level per agent, and the release automation installs with the skills CLI 1.11.0, which rejects `--force`. Release 8.1.7 moves the addon descriptors to coding-agents-kit v1.7.0, devcontainer-kit v1.5.2 and Dailybot v3.25.7. Release 8.1.8 changes only descriptor pins: herdr-peers v2.4.3, AI Diff Reviewer v3.4.5, coding-agents-kit v1.7.1 and devcontainer-kit v1.5.3.

## Release 8.2.0: images and audio, and a new editor

Release 8.2.0 supports the new releases of four addon products; no contract or schema changes. The descriptors pin coding-agents-kit v1.8.0, herdr-peers v2.6.0, deepworkplan-vim v2.0.1 and devcontainer-kit v1.6.0.

- **Images and audio in a plan.** A task that names the files to produce can have a Codex account generate them with `ak image` or `ak audio`, or ask a peer agent through Herdr. It needs the plan's `agent_delegation` grant and a Codex account signed in with ChatGPT; audio also needs the Sound plugin. The kit checks that a file is whole, not that it looks or sounds right.
- **Follow-up turns.** While its task is still open, a lead can send a headless delegate a correction with `ak run --resume`, in the same worktree.
- **DeepWorkPlan Vim 2** is a new editor to review what agents changed, under the MIT license and with no plugins. It has no plan browser, lanes view or Markdown preview, so an agent upgrades a version 1 install only after an explicit yes.
- **Windows.** The herdr-peers helper and its autopilot run natively there.
- **A clearer warning.** An installed `vim` or `devcontainer` product whose interface the pack does not support now gives its warning; before, it stayed silent.

The final v7 release was **7.12.2**.

Installed skill release: **8.2.0**.
