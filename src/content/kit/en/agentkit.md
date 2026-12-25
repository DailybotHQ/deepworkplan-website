---
title: Agentkit
description: "One command for every terminal coding agent: an account per profile, ak pick for the one with the most room, autonomy with an opt-out, and headless runs."
kind: addon
lang: en
order: 8
---

# Agentkit addon

Every terminal coding agent has its own flags for continuing a session, its own way to keep a second account apart, its own headless mode and its own switch for skipping permission prompts. **[coding-agents-kit](https://github.com/DailybotHQ/coding-agents-kit)** puts one command surface over all of them: `ak <kind> [@profile]`.

This addon integrates the kit into **DWP v8** (pack `v8.2.0`) as the **headless** delegation transport. It is optional: without it, every task runs in the current session, exactly as before. The kit itself is an MIT product that works without Deep Work Plan.

Deep Work Plan has four pillars: spec-first plans, the repository as the harness, loop engineering, and measured efficiency. Addons and integrations can extend the harness and loop; the methodology works on its own.

## What the kit gives you

- **One grammar for every CLI.** `ak claude`, `ak codex`, `ak cursor`, `ak opencode`, `ak pi`, `ak cline`, `ak grok` and `ak antigravity`, plus provider routes (Z.AI GLM, Azure OpenAI, xAI and the Gemini API), with the same session flags: `-c` continues, `-r <id>` resumes.
- **Profiles.** `ak claude @work` runs a second account in its own home, kept apart from the first.
- **Headless runs.** `ak run <kind> -- "<prompt>"` runs one prompt non-interactively and returns a documented exit code, optionally as one JSON object.
- **Images and audio.** `ak image`, `ak audio` and `ak media` let any agent or script get media files from a Codex account ([how it works](#images-and-audio)).
- **A doctor.** `ak doctor --json` reports which CLIs are installed, the profiles, and the names of the keys that are set — never their values.
- **Verified installs.** `ak install <cli>` installs a missing CLI from its vendor's official channel at a pinned version, checked against a pinned sha256 or the npm registry's integrity.
- **Familiar names.** Two alias presets, off until you turn them on: `classic` (`claudex`, `codexx`, `cursorx`, `opencodex`, `pix`, `clinex`, `grokx`) and `providers` (`claude-glm`, `codex-azure`, `codex-xai`, `pi-glm`, …), each one `ak <kind>`.

## Accounts, quota and choosing an account

The kit treats every login or key you hold as an **account**: one CLI × one profile. Since `v1.0.1`, every profile — `@default` included — is an independent account in its own directory under the profiles root, preventing state leakage and credential collisions. `ak profiles` lists them with their login state and the names of their keys; `ak profiles --json` gives tools the same list (schema `profiles-v1`). Since `v0.5.1` it reports where Claude Code's token really is — `file`, `keychain` (macOS), `none` or `unknown` — by presence only, never reading the secret, and a Cursor login on Linux, in a container or on a Linux host, is recognised. Since `v0.5.2`, `AGENTKIT_DEFAULT_PROFILE_<CLI>` names the account a bare `ak <cli>` uses (a positional `@profile` still wins), which is how a dev container picks the host account it shares. Since `v0.5.3`, `ak codex` adds `--no-daemon` when a Codex home shared with another machine records a background daemon that is not on this one.

`ak usage` (also `ak status`) lists every account of every CLI the kit knows, one row per account and profile, under its CLI: live quota for Claude Code subscriptions (5-hour, weekly and per-model windows), Codex ChatGPT logins, Z.AI coding-plan keys and, since `v0.7.0`, Antigravity Google logins on Linux and in containers (the five-hour and weekly windows of agy's own `/usage` panel). An account whose quota cannot be read still has its row: `n/d` with how it is connected and why — Cursor, Grok, xAI, Azure OpenAI, a Gemini API key, or an Antigravity login kept in the macOS Keychain — or `no login` with the command that logs it in, so the table also shows which accounts of each CLI are connected. It is read-only: it never refreshes a login, never prints a token and never writes under a profile. `--json` gives tools the same list (schema `usage-v1`). The usage endpoints are vendor-internal and unofficial.

`ak pick <kind>` reads the same rows and names the account with the most room. `--count N` returns up to N accounts, best first; `--exclude @<profile>` keeps a busy one out; `--model` counts one model's weekly window; `--need 5h:40` refuses to pick without that much room. `--json` gives the schema `pick-v1`.

```bash
ak usage                   # quota of every account and profile
ak pick claude --count 3   # the three Claude accounts with the most room
ak claude @work --trust-cwd  # a second account, folder pre-trusted
ak profiles --json         # profiles-v1, for tools
ak setup verify            # ordered checks, each with its repair command
```

`--trust-cwd` (or `AGENTKIT_TRUST_CWD=1`) pre-trusts the folder the agent starts in, so Claude Code and Codex open without their folder-trust screen. `ak setup probe | verify | docker` is a read-only helper, driven by the `agentkit-setup` skill, that inspects the machine, checks the install and renders a pinned, verified container recipe.

## Several agents, several accounts

The `agentkit-orchestrate` skill (`ak --skill orchestrate`) teaches an agent to spread work over several agents, accounts and vendors. Since kit 1.6.0 it uses two commands instead of a manual loop: `ak run <kind> --pick --failover N` runs one headless delegate on the account `ak pick` names and moves to another account (or, with `--fallback`, another kind) only when the attempt never started or a fresh usage reading shows the account spent; `ak fanout run --tasks FILE` runs N tasks as N lanes, each in its own git worktree on a new branch, and prints one `fanout-v1` result. The repository's own gate still checks every result. `ak fanout` never merges, pushes or rebases, and `ak fanout clean` keeps uncommitted work and unmerged commits unless told otherwise. The kit observes, computes and runs; it never schedules. The lead — you, or an agent you asked — decides, using only your own accounts and within each vendor's terms.

For long, interactive lanes, each lane runs in a [Herdr](/kit/herdr) pane on its own account. The methodology chapter [Running many agents](/methodology/06-orchestration) describes the whole model: a lead and its lanes, accounts chosen by headroom, herdr-peers coordination, and one branch and one release per repository; [Swarm autonomy](/methodology/07-swarm-autonomy) adds capacity checks, handoff and lead succession.

## Capacity and leases

From `v0.6.0` an agent can ask how much room its own account has, cheaply, at every task boundary — the signal that lets a swarm hand work on before an account runs out ([Swarm autonomy](/methodology/07-swarm-autonomy)).

- **`ak capacity --self --json`** (schema `capacity-v1`) gives the running account's `headroom_pct`, its `binding_window`, `resets_at` and a `verdict`: `ok`, `low` (25 % or less), `critical` (10 % or less, or rate-limited) or `unknown` (no quota source: Cursor, Grok, or Antigravity on macOS). It uses `ak pick`'s arithmetic, so the two never disagree, and reads a usage cache kept for 300 seconds (`--max-age`), so a check at every task boundary stays cheap. `--self` resolves the account `ak` launched; outside an `ak` launch it exits 3 and never guesses. `ak usage` still reads live and refreshes the cache.
- **Thresholds and drills.** `AGENTKIT_CAPACITY_LOW` and `AGENTKIT_CAPACITY_CRITICAL` (or `--low` and `--critical`) move the thresholds. `AGENTKIT_CAPACITY_CAP=@<profile>=<pct>` can only lower a reading — it is how a drill makes an account look poor — and can never make one look richer.
- **`ak lease <kind> @<profile> --owner <addr>`** holds an account for one lane; `ak lease release …` frees it once a successor has accepted the handoff, and `ak lease ls` lists the leases (schema `leases-v1`). A Codex profile takes a single lease — one writer per auth file — and only the owner releases a lease. Leases expire and are advisory records of numbers, profile names and pane addresses, never a credential.
- **`ak pick <kind> --owner <lead>`** counts every active lease, the owner's own included: it ranks candidates by `headroom / (1 + leases)` and never offers a leased Codex account, not even to its holder. `--reuse @<profile>` hands one of the owner's own leases on, for example to a lane's successor. Without `--owner` the ranking is unchanged.

```bash
ak capacity --self --json                        # this agent's own room and verdict
ak lease claude @work --owner local:w2:p1        # hold an account for a lane
ak pick codex --owner local:w1:p1 --count 2      # skip accounts leased to others
```

Work moves only among the accounts you declared for the plan, within each vendor's terms: no agent creates an account, renews a login or spends a Codex reset. The Deep Work Plan pack reads the verdict through its own helper and turns it into continue, prepare or hand off; without the kit, or with an older one, capacity is reported as unknown, never as ok.

## Images and audio

Since kit 1.8.0, any agent or script can ask a Codex account for images and audio. Codex generates with its own login; `ak` checks the files, places them where you asked and prints their paths. Codex is the only agent that generates today.

```bash
ak image -o hero.png --aspect 16:9 -- "A lighthouse at dusk, flat illustration, no text"
ak audio -o ding.mp3 --type sfx --seconds 2 -- "One soft bell, close and dry"
ak media -o cover.png -o theme.mp3 -- "A cover and a short theme for a podcast about the sea"
ak media check --json   # which accounts can generate, and what is missing
```

**What you need**

- Images: a Codex account logged in with ChatGPT.
- Audio: also the Sound plugin (`audiogen`), installed once in each profile: open `ak codex @work`, then `/plugins`, and choose Sound. `ak` never installs a plugin or signs in for you.
- `ffmpeg`, for every format except PNG and WAV.

**What to expect**

- `ak` proves that a file is whole and in the format its name says. It does not judge how it looks or sounds: check the result yourself.
- An existing file is never replaced without `--overwrite`. `--skip-existing` keeps the valid files and makes only the missing ones.
- Each generation counts against the account's own limits, so nothing is retried on its own.
- The generating agent can write only in a private job folder, whatever the permission posture.
- One request takes up to 8 images, 8 reference files (`--ref`) and 180 seconds of audio. `ak media batch FILE` runs up to 32 jobs, at most 4 at a time.
- `--new-voice` lets the agent create and save one voice in the account. Without it, a request that needs a new voice stops as `blocked`.

To ask a Codex agent that is already open in another pane, `ak media brief` writes the request and `ak media verify` checks the files it returns. All the options are in the kit's [media guide](https://github.com/DailybotHQ/coding-agents-kit/blob/v1.8.0/docs/media.md).

## Install

```bash
git clone --branch v1.8.0 https://github.com/DailybotHQ/coding-agents-kit && ./coding-agents-kit/install.sh
ak doctor
```

Requirements: `bash` on macOS or Linux, and `python3` 3.9 or newer; nothing else. Windows uses `install.ps1`. Pin `v1.8.0`: `v0.2.0` and `v0.2.1` are unsupported. Verify a release with its `SHA256SUMS` asset.

| Item | Value |
|---|---|
| Product | `DailybotHQ/coding-agents-kit`, tag `v1.8.0`, interface 1 |
| Registry key | `agentkit` in `.dwp/config.json` |
| Transport | headless: one `ak run` per delegate in a dedicated git worktree |
| Provides | `subagents`, `cancel_children`, `model_routing` |
| Requires | the plan contract's `agent_delegation` grant |

**Stable since `v1.0.0`.** The kit's public interface follows semantic versioning and changes incompatibly only in a new major version: the command surface (`ak <kind> [@profile]` for every kind in `providers.toml`, and every verb with its documented flags), the permission posture, interface 1 (`ak doctor --json`, `ak env`, the `ak run` grammar and envelope), the JSON schemas (`doctor-v1`, `usage-v1`, `pick-v1`, `capacity-v1`, `leases-v1`, `profiles-v1`, `setup-probe-v1`, `setup-verify-v1`), and the installed layout and env-file variable names. `v1.0.0` changes no command, flag, key or schema from `v0.7.1`.

Release 1.2.0 adds **`ak last`**: every interactive launch records its kind and profile per working directory; `ak last` relaunches it with `-c` (continue the newest session there) in any terminal, `ak last -r` opens the CLI's picker in that account, and `ak last ls` lists the record. A launch inside a Herdr pane also survives a Herdr restart or a reboot: the pane comes back through `ak --resume` in the same account, with its key from the env file and its permission posture intact (`AGENTKIT_HERDR_RESUME=0` turns it off).

Kit v1.3.0 (interface 1 unchanged) adds **pick-v2**: `ak pick --kinds codex,claude` ranks across kinds, `--model-for KIND=NAME` overrides the model per kind, and `--json` returns the launch contract — `launch.argv` with `launch.permissions` (`auto` or `ask`) and a `qualifies: false` form. `--model` becomes a head flag mapped to each CLI's own flag (codex `-m`) — a behaviour change for scripts that passed `--model` through.

Kit v1.4.0 (interface 1 unchanged) adds **`ak update`**, human-invoked only: it brings a CLI to the vendor's newest release with `ak install`'s verification — discover, verify, install and re-pin this kit's `providers.toml` atomically (a `.bak` is kept). `--take-over` replaces a vendor-managed symlink, downgrades are refused unless named, and the update only counts when PATH resolves the new release.

## From coding-agents-kit 1.5.0 (interface 1)

This release adds a `tokens` field to `ak run --json`, containing only counts reported by the CLI (`input`, `output`, `cache_read`, `cache_write` and `total`). Unreported values remain `null`; the kit never imputes them. `ak usage --json` adds an `advisory` block with `runs`, `tokens` and `coverage`. It is informational and never changes vendor quota windows, the capacity verdict or `ak pick` eligibility.

When `--ask` or `AGENTKIT_PERMISSIONS=ask` is active, `ak` now enforces each CLI's explicit ask mode; CLIs without an ask flag are unchanged. Under this opt-out, pick-v2's `launch.argv` ends with `--ask`. herdr-peers (v2.0.2) or later accepts that trailing argument; v2.0.1 refuses it.

## From coding-agents-kit 1.5.1 (interface 1)

A patch release; the `ak doctor --json` shape is unchanged. `ak install` and `ak update` now install npm CLIs with `--include=optional`, so Codex keeps its per-platform native binary. An installed CLI must start (`--version` exits 0, probed without key variables); otherwise `ak` reinstalls it once and then reports a failed install with the CLI's own error. `ak doctor` flags a CLI that resolves but does not start and names the repair.

## From coding-agents-kit 1.6.0 (interface 1)

Every change is additive; without the new flags, the `ak run` envelope, the argv each CLI receives and the exit codes are unchanged.

- **`ak run --pick`** chooses its own account, with `--failover N` (0–3), `--fallback KIND,…`, `--owner ADDR` for a lease per attempt and `--exclude @profile`. It moves on only when `--cwd` is a git work tree left exactly as it was; a plain failure or a timeout is never retried.
- **`ak fanout run|ls|clean`** runs N tasks as N parallel lanes in their own worktrees and prints one `fanout-v1` result.
- **`ak ps [--all] [--json]`** lists running interactive sessions and the account each one uses (`sessions-v1`), without querying a vendor; herdr-peers 2.4.0 reads it to show accounts and usage on its fleet map.
- **A declared account pool**: `--only @a,@b` or `AGENTKIT_POOL` keeps every choice, failover included, inside those profiles.
- **A model policy** in `~/.config/agentkit/models.toml` sets a default model per kind or CLI, a model per task class (`--class reasoning|execution`), a deny list and a version floor. It refuses with exit 2 and never substitutes another model; without the file nothing changes.
- `ak usage` keeps showing the last known reading of an account it cannot read now, dimmed and dated, and never uses it to pick an account.
- New schemas `sessions-v1`, `fanout-v1` and `run-envelope-v1`; optional keys `last_known` in `usage-v1` and `class` in `pick-v2`.

Kit v1.6.2 is a maintenance release with no runtime change.

## From coding-agents-kit 1.7.0 (interface 1)

A minor release; interface 1 is unchanged.

- **Qwen Code** (`ak qwen`): profiles through `QWEN_HOME`, `--yolo` as its autonomy flag, `--approval-mode default` under the opt-out, and `ak install qwen` pinned to npm integrity.
- **Local models**: `claude-local`, `codex-local`, `opencode-local`, `pi-local` and `qwen-local` route each CLI to a model served by LM Studio (the default address), Ollama, llama.cpp or vLLM. `LOCAL_LLM_MODEL` names the model, which is never assumed, and `LOCAL_LLM_HOST` moves the server.
- **Kind aliases** (`AGENTKIT_KIND_ALIASES`): names of your own for any kind, accepted by every command; an alias never shadows a kind or a CLI.
- **Omarchy**: `@default` follows the subscription account Omarchy selected for Claude, Codex and Grok, and `ak doctor` shows an Omarchy section; `AGENTKIT_OMARCHY=0` turns it off. `ak update` skips a CLI owned by a distribution package instead of installing a copy the system one shadows.

Kit v1.7.1 is a patch: the local model kinds request up to 8192 output tokens by default (`LOCAL_LLM_MAX_TOKENS`, was 4096), and the kit's vendored skills move to pack 8.1.7, herdr-peers 2.4.3 and AI Diff Reviewer 3.4.5. Interface 1 is unchanged.

## From coding-agents-kit 1.8.0 (interface 1)

A minor release; interface 1 is unchanged, because keys and flags are only added.

- **Media commands**: `ak image`, `ak audio` and `ak media`, described in [Images and audio](#images-and-audio), and the `agentkit-media` skill (`ak --skill media`).
- **`ak run --resume ID`** gives a headless session another turn, for Claude, Codex, Cursor, OpenCode, Pi, Grok, Antigravity and Qwen Code. The run envelope now carries the `session_id` to resume.
- **More ways to run**: `--with <options> -- "<prompt>"` passes the CLI's own options, `--image FILE` attaches an image (Codex), `--prompt-file FILE` reads the prompt from a file, and `ak <kind> --headless` is another way to write `ak run <kind>`.
- **Models**: `--model`, `--class` and the model policy now also cover Cursor, Grok and Antigravity.

## Autonomy by default, with an opt-out that always wins

Since `v0.2.0`, `ak <kind>` launches every agent in **autonomy**: it adds the CLI's own autonomy flag, kept only in the kit's `providers.toml`. Autonomy is meant for disposable or sandboxed environments, such as a development container.

The **opt-out always wins**: `--ask` on one command, or `AGENTKIT_PERMISSIONS=ask` in the environment or the kit's env file, suppresses the flag even when the same command says `--auto`. An opted-out session passes the opt-out on to the agents it starts. On a host, set the opt-out.

The addon spells no autonomy flag and never passes `--auto`. It passes `--ask` when a plan records the opt-out. A plan that grants `agent_delegation` on a host accepts autonomous delegates confined to their own worktree, which is not a sandbox.

## What it adds to a plan

On a v7 or v8 plan whose contract grants `agent_delegation`, `execute` may hand a `parallel_safe` task to another CLI: it creates a dedicated git worktree, runs `ak run` there with a timeout, and collects the result into the plan's `analysis_results/delegations/`. The result is `asserted` evidence until the plan's own gate runner observes it. Cancelling a delegate stops its whole process tree.

## Agentkit or Herdr

| Situation | Use |
|---|---|
| A bounded `parallel_safe` task with a declared output | Agentkit (headless) |
| The task needs interaction, runs long, or lives on another machine | [Herdr](/kit/herdr) (a peer in a pane) |

The two compose: herdr-peers can launch a peer in a pane with the environment that `ak env <kind> @profile` prints. For many lanes at once, see [Running many agents](/methodology/06-orchestration).

Herdr-peers 2.0.0 uses this interface for its optional autopilot brain: `ak pick --kinds ... --json` returns the pick-v2 launch contract; Herdr validates it, requires `launch.permissions: ask`, then launches the returned `launch.argv`. The brain cannot enable autonomy or bypass flags. `ak update` remains human-invoked; the brain never updates CLIs.

## Notes

Optional and never required. API key values are never printed, logged or written to a config file; the documented exception is Cline, which receives its key on the command line. Result extraction for OpenCode, Pi, Cline and Grok is built from vendor documentation and has not yet been exercised against live accounts; unknown output falls back to raw text.
