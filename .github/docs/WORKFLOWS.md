# Workflows Reference

Complete reference for all GitHub Actions workflows in this repository.

**Stack:** Node.js 24.20.0, pnpm (via Corepack), ubuntu-latest runners, Astro static site.

---

## 0. ci.yml — Public hygiene, lint and tests

**Trigger:** every pull request and every push to `main`.

| Job | What it runs |
| --- | --- |
| `hygiene` (`public hygiene`) | `bash scripts/check-public-hygiene.sh` — no personal paths, private names, non-public addresses or secret-shaped literals in tracked files (ecosystem amendment A3 S3) |
| `lint-test` (`lint and test`) | `biome:check`, `astro:check`, `test` on Node 24.20.0 |

Read-only (`permissions: contents: read`); `actions/checkout` and `actions/setup-node` pinned by commit SHA (Dependabot keeps them current).

---

## 1. code_check.yml — Code Quality Validation

| Property | Value |
|----------|-------|
| **Trigger** | `pull_request` to `main` (opened, synchronize, reopened) |
| **Concurrency** | Per-workflow + PR number, cancel in-progress |

### Job: `code_check`

| Step | Name | What it does |
|------|------|-------------|
| — | Checkout | `actions/checkout@v4` |
| — | Setup Node | `actions/setup-node@v4` (24.20.0) |
| 0 | Get pnpm store path | Resolves `corepack pnpm store path` |
| 0a | Cache pnpm store | `actions/cache@v4` — caches the pnpm content-addressable store, keyed on `pnpm-lock.yaml` |
| 1 | Install Dependencies | `corepack pnpm install --frozen-lockfile` |
| 2 | Astro checks | `corepack pnpm run astro:check` — TypeScript validation |
| 3 | Biome checks | `corepack pnpm run biome:check` — linting & formatting |
| 4 | Tests | `corepack pnpm run test` |
| 5 | Build | `corepack pnpm run build` (includes prebuild → images:webp) |

**Secrets:** None (uses default `GITHUB_TOKEN`).

**Notes:**
- pnpm resolves platform-specific native bindings (`@rollup/rollup-linux-x64-gnu`, `@esbuild/linux-x64`, etc.) through `optionalDependencies` in the lockfile — no `--no-save` workaround needed.

---

## 2. pull_request_check.yml — PR Content and Size Validation

| Property | Value |
|----------|-------|
| **Trigger** | `pull_request` to `main` (opened, reopened, synchronize, edited) |
| **Concurrency** | Per-workflow + PR number, cancel in-progress |
| **Condition** | Only runs when PR is NOT merged |

### Job: `pull_request_content_and_size_check`

| Step | Name | What it does |
|------|------|-------------|
| — | Checkout | `actions/checkout@v4` with `AUTOMATION_GITHUB_TOKEN`, fetch-depth: 2 |
| 1 | Setup GitHub Config | Git config + `gh auth login` |
| 2 | Check PR size label | Reads existing size label from PR |
| 3 | Calculate PR Size | `git diff --shortstat` → apply size label |
| 4 | Check title length | Minimum 5 characters |
| 5 | Check body length | Minimum 10 characters |

**Size Labels:**

| Lines Changed | Label |
|---------------|-------|
| ≤ 50 | Size - XS |
| ≤ 100 | Size - S |
| ≤ 500 | Size - M |
| ≤ 800 | Size - L |
| ≤ 1500 | Size - XL |
| > 1500 | Size - XXL |

For L/XL/XXL PRs, a warning comment is automatically posted.

**Secrets:** `AUTOMATION_GITHUB_TOKEN`

---

## 3. check_packages_versions.yml — Package Update Detection

| Property | Value |
|----------|-------|
| **Trigger** | Scheduled: Tuesdays 15:00 UTC + `workflow_dispatch` |
| **Branch** | `feature__packages_versions_update` |

### Job: `check_packages_versions`

| Step | Name | What it does |
|------|------|-------------|
| — | Checkout | `actions/checkout@v4` with `AUTOMATION_GITHUB_TOKEN` |
| — | Setup Node | 24.20.0 with npm registry |
| 1 | Setup GitHub Config | Commits as "Dailybot" |
| 2 | Check/create branch | Creates `feature__packages_versions_update` if it doesn't exist |
| 3 | Install Dependencies | `corepack pnpm install --frozen-lockfile` |
| 4 | Check Packages | Runs `scripts/get_packages_upgrades.sh` |
| 5 | Check Git Status | Checks if `packages_upgrades_output.txt` was created |
| 6 | Reinstall | `corepack pnpm install --no-frozen-lockfile` with upgraded versions |
| 7 | Commit and push | Commits changes to upgrade branch |
| 8 | Create PR | `gh pr create` to `main` |

**Secrets:** `AUTOMATION_GITHUB_TOKEN`

**Helper script:** `scripts/get_packages_upgrades.sh`
- Runs `corepack pnpm run ncu:upgrade`
- Extracts lines with `→` (upgrade arrows)
- Creates `packages_upgrades_output.txt` as PR body

---

## 4. check_and_merge_packages_upgrades_pr.yml — Auto-Merge Package Updates

| Property | Value |
|----------|-------|
| **Trigger** | Scheduled: Tuesdays 20:00 UTC + `workflow_dispatch` |
| **Timing** | Runs 5 hours after package detection to allow CI checks |

### Job: `check_packages_versions_upgrades_pr`

| Step | Name | What it does |
|------|------|-------------|
| — | Checkout | `actions/checkout@v4` with `AUTOMATION_GITHUB_TOKEN` |
| — | Setup Node | 24.20.0 |
| 1 | Setup GitHub Config | Git config + `gh auth login` |
| 2 | Find PR | Search for open PR from `feature__packages_versions_update` |
| — | Get PR body | Retrieve PR metadata |
| 3 | Check mergeable state | `gh api` → if `clean`, auto-merge with `gh pr merge` |

**Secrets:** `AUTOMATION_GITHUB_TOKEN`

**Key behavior:** Only merges if PR mergeable state is `clean` (all CI checks passed, no conflicts). If not clean, the PR remains open for manual review.

---

## 5. release_and_publish.yml — Version Bump and GitHub Release

| Property | Value |
|----------|-------|
| **Trigger** | `pull_request` to `main`, type: `closed` (only when merged) |
| **Concurrency** | Per-workflow + PR number, cancel in-progress |

**Deployment:** Cloudflare Pages deploys automatically on push to `main`. This workflow does **not** deploy. It has **3 chained jobs**:

### Job 1: `check_pr_size_label`

Extracts the PR's size label and maps to emoji for the workflow summary.

### Job 2: `release_and_publish` (depends on: Job 1)

| Step | Name | What it does |
|------|------|-------------|
| 0-0a | Cache | pnpm store, keyed on `pnpm-lock.yaml` |
| 1 | Setup GitHub Config | Git config |
| 1a | **Dogfood — refresh addon skills** | Resolves the latest tag of `DailybotHQ/agent-skill` and `DailybotHQ/ai-diff-reviewer` via `gh release view`, and if either is newer than the vendored copy under `.agents/skills/`, runs `npx --yes skills@1.11.0 add https://github.com/<repo>/tree/<tag> --skill <name> -y`, asserts the version invariant, and commits `chore: dogfood vendored skills to (…)`. **Does not touch `deepworkplan`** (repo-adapted). **Runs before Step 2** so the dogfood commit lands in the release notes. See "Dogfood step" below for details. |
| 2 | Release notes | Runs `scripts/get_github_release_log.sh` — includes the dogfood commit from Step 1a if it exists |
| 3 | Prepare release | `corepack pnpm install --frozen-lockfile && corepack pnpm run release` + push tags to main (pushes the dogfood commit alongside the version-bump commit + tag in one atomic push). `prepare_release.sh` also rolls `CHANGELOG.md`'s `[Unreleased]` into the new version (`.github/scripts/release_changelog.py`; empty → the commit subjects) inside the same release commit |
| 4 | Get release tag | Extract latest tag |
| 4a | Release assets | `.github/scripts/release_assets.sh <tag>`: `release_notes.md` = the tag's `CHANGELOG.md` section; `SHA256SUMS` = sha256 of every tracked file under `public/` and `cli/` (ecosystem amendment A3 S4) |
| 5 | Publish release | `ncipollo/release-action@v1` with `bodyFile: release_notes.md` and `artifacts: SHA256SUMS` (annotated tag from Step 3) |

**Helper script:** `scripts/get_github_release_log.sh`
- Reads `git log --pretty=oneline`
- Stops at the previous release commit
- Skips merge commits
- Prefixes each entry with `🚩`
- Creates `git_logs_output.txt` as release body

#### Dogfood step (Step 1a)

**Purpose.** Every website release should ship with a current snapshot of the **addon** skills (`dailybot`, `ai-diff-reviewer`). Rather than a scheduled/autonomous refresh, the update happens **exactly when the maintainer decides to cut a release** — no background cron.

**Intentional exclusion — `deepworkplan`.** The DWP skill under `.agents/skills/deepworkplan/` is **repo-adapted** and is **not** auto-refreshed. A blind `skills add` would overwrite local adaptation. Update it only via an explicit, reviewed change that re-adapts it to this repository (see AGENTS.md → Vendored agent skills).

**What runs.**

1. `gh release view --repo <owner/repo> --json tagName -q .tagName` for `DailybotHQ/agent-skill` and `DailybotHQ/ai-diff-reviewer` to resolve the latest tag.
2. Reads the currently vendored versions from `.agents/skills/{dailybot,ai-diff-reviewer}/SKILL.md` frontmatter (and reports the pinned `deepworkplan` version in the step summary for visibility only).
3. Per-skill "moved" flag → only installs the addon skills that actually changed. Commit subjects list only the moved skills.
4. `npx --yes skills@1.11.0 add https://github.com/<repo>/tree/<tag> --skill <name> -y` — exact same command any downstream consumer would run. The CLI is pinned because skills 1.11.0 removed `--force` from `add` (an existing install is overwritten by default), and the tree-URL source pins the tag on every CLI version, which `<repo>@<tag>` does not. Serves as a live smoke test that the upstream release is installable. Both `--yes` AND `-y` are required — the former covers npm's own proceed prompt, the latter covers the `skills` CLI's agent-picker prompt; dropping either hangs the workflow in a non-TTY runner.
5. Version invariant: the installed `SKILL.md` frontmatter `version:` MUST equal the requested tag. Fails the release if not — refuses to publish a website tag that misrepresents its vendored skills.
6. If any files changed, commits `chore: dogfood vendored skills to <list>` locally. Step 3's `git push --follow-tags` sends this commit alongside the version-bump commit and the tag in a single atomic push. Staging paths are limited to `.agents/skills/dailybot`, `.agents/skills/ai-diff-reviewer`, and `skills-lock.json`.

**Failure semantics.**

| Failure | Behavior |
|---------|----------|
| `gh release view` fails for one upstream repo (rate limit, transient outage) | Warns; skips that skill. The other auto-refreshed skill (and the release) proceed. |
| `npx skills add` fails | **Fails the release** — real upstream breakage, must be surfaced. |
| Version invariant mismatch after install | **Fails the release** — refuses to commit a misrepresented dogfood snapshot. |
| Both auto-refreshed addon skills already at latest | Clean no-op — no dogfood commit, release proceeds. |

**Manual refresh outside of a release.** For addons: do it locally (`npx skills add https://github.com/<repo>/tree/<tag>`) on a PR branch and merge as a normal `chore:` change — that will trigger a release naturally. For `deepworkplan`: never rely on release dogfood; re-adapt deliberately on a reviewed PR.

### Job 3: `cleanup_caches` (depends on: Job 2)

See [DEPLOYMENT.md](./DEPLOYMENT.md) for Cloudflare Pages setup.

Dispatches a `cleanup_caches` event via GitHub API.

---

---

## Workflow Dependencies

```
pull_request_check        code_check
         │                       │
         ▼                       ▼
  release_and_publish       (independent, PR-scoped)
         │
         ▼
  cleanup_caches
```

**Note:** Cloudflare Pages deploys independently on push to `main` (configured
in Cloudflare dashboard). Pull requests are validated by the standard
repository checks; this website has no AI Reviewer GitHub Actions workflow.

---

## External Actions

| Action | Version | Used In |
|--------|---------|---------|
| `actions/checkout@v4` | v4 | All workflows |
| `actions/setup-node@v4` | v4 | All workflows |
| `actions/cache@v4` | v4 | code_check, release_and_publish |
| `ncipollo/release-action@v1` | v1 | release_and_publish (job 3) |
