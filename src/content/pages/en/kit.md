---
title: "The Deep Work Plan Kit"
description: "The skill and its nine sub-skills, commands, agent adapters, onboarding presets, opt-in add-ons, and examples that make Deep Work Plan runnable anywhere."
lastUpdated: 2026-11-16
---

Deep Work Plan has four pillars: spec-first plans, the repository as the harness, loop engineering, and measured efficiency. Addons and integrations can extend the harness and loop; the methodology works on its own.

## The Deep Work Plan Kit

The kit is everything you need to run the methodology in practice. It is installed from
`DailybotHQ/deepworkplan-skill`:

```bash
npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.2.0 --skill deepworkplan -y
```

The current 8.x pack creates new plans with the v8 contract (`plan-contract/v8`) by default. Plans of v7, v6 and v5 keep their recorded generation; migration happens only through an explicit `refine` migration.

### The skill and its sub-skills

The Deep Work Plan skill is a router plus nine sub-skills:

- **create** — decompose a goal into a structured plan (`/dwp-create`).
- **execute** — run a plan task by task, validating each gate (`/dwp-execute`).
- **refine** — add, remove, or reorder tasks while preserving completed work (`/dwp-refine`).
- **resume** — reconstruct state and continue an interrupted plan (`/dwp-resume`).
- **status** — report progress without making changes (`/dwp-status`).
- **verify** — objectively check repository and plan conformance (`/dwp-verify`).
- **onboard** — make a repository AI-first (`/deepworkplan-onboard`).
- **author** — create or evolve the repo's own skills, agents, and commands (`/skill-create`, `/agent-create`).
- **upgrade** — safely move an installed skill to a newer release (`/dwp-upgrade`).

### Commands

Thin slash commands delegate to the sub-skills and addons:

- `dwp-create`, `dwp-execute`, `dwp-refine`, `dwp-resume`, `dwp-status`, `dwp-verify`, `dwp-upgrade` — the plan-execute-verify loop.
- `skill-create`, `agent-create` — delegate to the author sub-skill.
- `lib-upgrade` — delegates to the dependency-upgrade addon (installed only when that addon is accepted).

### Adapters

Thin per-agent integrations for Claude Code, Cursor, OpenAI Codex, GitHub Copilot, Google Gemini, OpenCode, Windsurf, Cline, Antigravity, OpenClaw, Hermes, and cloud/background agents (Claude Code remote tasks, Codex cloud, Jules-class). OpenClaw and Hermes are autonomous agent platforms that run plans under the unattended execution profile, driven by heartbeat or cron scheduling.

### Onboarding presets

Per-stack reasoning guides the onboard flow uses to adapt docs, skills, and validation commands —
never templates. Six presets: Django, Vue + Vite, Astro/Svelte, Node/TS service, Python package/CLI,
and a generic fallback.

### Addons (opt-in)

Capabilities the onboard flow layers onto a repo. Seven are optional and never part of the AI-first baseline; the AI Diff Reviewer local review is required since standard 2.3.0:

- **Devcontainer** — a reproducible, isolated dev container with persistent AI-CLI auth.
- **Dailybot** — plan-lifecycle reporting (kickoff, significant task, blocked, completion) for teams using Dailybot, plus access to the full Dailybot agent skill (3.25.7: chat, check-ins, forms, ask AI, Plan, per-repo API keys, and more).
- **Dependency upgrade** — package-manager-agnostic, batched, validated, revertible upgrades.
- **Design system** — an interface-scoped `DESIGN.md` (at `docs/DESIGN.md`, referenced from `AGENTS.md`) reasoned from the repo's real design source, with profiles for visual UI, styled CLI output, and conversational messaging, so agents generate on-brand interface output; a detected design system makes the offer mandatory while installation stays acceptance-gated — the visual profile is strongly recommended when detected, the CLI and conversational profiles are recommended when detected and always asked about.
- **AI Diff Reviewer** — the required local review: onboarding installs [AI Diff Reviewer](https://github.com/DailybotHQ/ai-diff-reviewer) v3 + `.review/extension.md`, and every Final Review's security pass runs it; optional Flow B adds a CI PR merge gate sharing the same extension, offered explicitly and never installed unrequested.
- **[Herdr](/kit/herdr)** — interactive delegation: a plan hands a bounded task to a coding agent in another Herdr pane and records its single authorized reply.
- **[DeepWorkPlan Vim](/kit/vim)** — the terminal editor to review what coding agents changed: file explorer, finder and side-by-side git diff.
- **[Agentkit](/kit/agentkit)** — one `ak` command for every terminal coding agent, and headless delegation of bounded plan tasks.

### Ecosystem

**The methodology works alone. Addons amplify it.** Each addon is a thin integrator inside the Deep Work Plan skill, pinned by tag to a product with its own repository, release and interface version. Every product works without Deep Work Plan, and no addon is required.

- **Deep Work Plan skill** — Create, execute, verify, resume and refine plans. Needs no addon.
- **[herdr](/kit/herdr)** — Peers in Herdr panes, on any machine: interactive delegation with one authorized reply. Pinned at `herdr-peers@v2.6.0`.
- **[agentkit](/kit/agentkit)** — One ak command for every terminal coding agent: autonomy by default with an opt-out, and headless delegation in a worktree. Pinned at `coding-agents-kit@v1.8.0`.
- **[devcontainer](/kit/devcontainer)** — Each repository's own dev container from one template: agents through ak, Herdr both ways, SSH keys only on opt-in. Pinned at `devcontainer-kit@v1.6.0`.
- **[vim](/kit/vim)** — The terminal editor to review what agents changed: explorer, finder and side-by-side diff. Pinned at `deepworkplan-vim@v2.0.1`.

The addon registry and descriptors ship in Deep Work Plan v8: `v8.2.0`

### Examples

Worked, before-and-after walkthroughs.

- [Browse the kit](/kit)
- [Quickstart](/quickstart)
- [See examples](/examples)
