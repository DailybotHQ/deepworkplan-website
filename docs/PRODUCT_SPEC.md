# Product Specification

## Overview

**Deep Work Plan** ([deepworkplan.com](https://deepworkplan.com)) is the official website for the **Deep Work Plan (DWP)** methodology — a framework-agnostic, agent-agnostic approach for AI coding agents to execute complex, multi-step software work reliably over hours or days.

The site has three jobs: (1) explain and sell the methodology, (2) host the readable specification, and (3) catalog the kit (presets, adapters, commands) used to install DWP into a repository. It is a fast, fully multilingual (17 active languages: en, es, pt, zh, ja, de, fr, ko, ru, it, tr, id, vi, hi, pl, uk, th) static site, and it **dogfoods** the methodology it documents.

Beyond turning a repository AI-first, DWP lets that repository **evolve its own kit** and **maintain itself**:

- **The author sub-skill** — invoked through `/skill-create` and `/agent-create`, it reasons about the repository's existing `.agents/` layout and conventions and authors new skills, agents, or thin command delegators that match them, keeping the catalog in sync. The repository grows its own kit instead of inheriting a generic one. The same sub-skill backs the mandatory Skills & Agents Discovery task.
- **Maintenance add-ons** — opt-in extensions, never required for conformance (the AI Diff Reviewer local review is the one required component since standard 2.3.0; its CI surface stays optional). The **dependency-upgrade** add-on reasons about the repository's actual package manager (not assuming npm) and upgrades dependencies in small, validated, revertible batches, running the repository's real gate after each batch.
- **The v8 ecosystem** — the methodology works alone; optional addons are thin integrators to products that work without DWP: Herdr peers (`/kit/herdr`, herdr-peers), coding-agent account and launch tooling (`/kit/agentkit`, coding-agents-kit), the development container (`/kit/devcontainer`, devcontainer-kit), and the editor (`/kit/vim`, deepworkplan-vim). The kit index shows them on one plate. Their current released versions are recorded in `src/lib/ecosystem-pins.ts`; do not copy a second pin list into this product brief.

### This repository dogfoods DWP

The website repository practices the methodology it documents. The official DeepWorkPlan skill is **vendored and repo-adapted** under `.agents/skills/deepworkplan/` (tracked in git; not auto-overwritten on release). Addon skills (`dailybot`, `ai-diff-reviewer`) are also vendored and **are** refreshed to latest upstream on every website release. A committed `skills-lock.json` pins install provenance. Also committed: the thin `dwp-*` command delegators (`/dwp-create`, `/dwp-execute`, `/dwp-refine`, `/dwp-resume`, `/dwp-status`), the `/skill-create` and `/agent-create` delegators that route to the author sub-skill, the `/lib-upgrade` delegator for the dependency-upgrade add-on, the `/quickstart` adoption flow, and the docs. All Deep Work Plan output lives in the gitignored `.dwp/` directory (`.dwp/plans/`) — Lite and Full plans alike, with no separate draft artifact. See [Architecture → Dogfooding DWP](ARCHITECTURE.md#dogfooding-dwp) and [Architecture → Vendored agent skills](ARCHITECTURE.md#vendored-agent-skills) for details.

### This repository is also the ecosystem hub

The same repository is the coordination point for the public DeepWorkPlan ecosystem: the `deepworkplan-skill` pack and its addons (ai-diff-reviewer, the Dailybot agent skill, devcontainer-kit, coding-agents-kit, deepworkplan-vim, herdr-peers). For the people who maintain that ecosystem it offers one place to clone every repository, see each one's role and validation gate, and plan a change that spans several of them — while each repository keeps its own history, reviews and releases. Its promise to site readers is consistency: every version and install line the site shows points at something an ecosystem repository has actually released. See [Ecosystem Context](ECOSYSTEM_CONTEXT.md) and [Cross-Project Standards](CROSS_PROJECT_STANDARDS.md).

## Positioning

**Primary identity:** The methodology site for planning and executing complex software work with AI coding agents.

**Value proposition:** A serious, neutral, technical standard that turns ad-hoc agent prompting into a repeatable, validation-first, resume-safe workflow. A Deep Work Plan is a directory of markdown files — a plan overview, per-task instruction files, a running progress log, and utility prompts — that together hold all the state an agent needs to begin, continue, and complete a body of work.

The v8 narrative has four pillars: spec-first planning for one work episode; the repository as the harness; loop engineering, in which registered plans can run through completion under recorded authority; and measured efficiency, reported as instruction bytes per flow when a measurement path exists. The methodology works alone; addons amplify it. Do not describe DWP as SDD or claim an unmeasured comparative advantage. Use the working lead sentence, *“Spec-first, loop-closed: the repository is the harness and the plan runs itself to done.”*, and the pull quote, *“Spec-first says what; the harness says where; loop engineering says how it finishes.”* Both are editorial copy and may be replaced at the DeepWorkPlan 8.0.0 tag.

**Tone:** Serious, neutral, specification-grade. No hype, no exclamation marks in body copy, sentence-case headings. This is a methodology-and-spec site, not a personal blog or portfolio.

## Vision

Build a fast, accessible, multilingual site that:

- Communicates within seconds what DWP is and who it is for
- Presents the methodology clearly enough that an engineer can adopt it from the page
- Publishes the normative specification in a readable, navigable form
- Catalogs the installable kit (presets, adapters, commands) for real repositories
- Serves agent-friendly Markdown endpoints so AI agents can consume content natively
- Supports all 17 active languages at full parity
- Delivers excellent performance and accessibility (Lighthouse 90+, WCAG AA)
- Is easy for AI agents and humans to maintain and extend

## Target Audience

1. **Engineers adopting DWP** — Developers who want a repeatable workflow for driving AI coding agents through complex work.
2. **AI-agent users** — People orchestrating Claude Code, Codex, Cursor, Gemini, and similar agents who need structure, validation gates, and resume safety.
3. **Engineering leaders / teams** — Adopters evaluating a methodology for reliable agent-assisted delivery across a codebase.
4. **AI agents themselves** — LLMs and coding agents that read the spec and methodology via Markdown endpoints to learn or apply the workflow.
5. **Contributors** — People extending the methodology, presets, adapters, or commands.

## Key Features

### 1. Homepage

**Purpose:** Communicate what DWP is, who it is for, and where to go next — fast.

**Sections:** The hero uses the eyebrow “Spec-first · closed-loop”, headline “Turn your repo into one any AI agent can finish work in.”, and subtitle “Your repository holds the plan, the context and the checks, so the work survives restarts, moves between agents and keeps looping until every gate passes — within the authority you grant.” The existing lead sentence, “Spec-first, loop-closed: the repository is the harness and the plan runs itself to done.”, remains the JSON-LD/brand line, not the visible headline. The homepage also has a concise DWP explainer, the four narrative pillars, core principles, entry points into the methodology/spec/kit readers and `/quickstart`, and a primary call to action.

### 2. Methodology Reader

**Purpose:** Explain and teach the methodology — the primary content of the site.

**Features:**
- Multilingual content collection (`methodology/{en,es,pt,zh,…}/`, 17 active languages)
- Narrative docs: what DWP is, how to adopt it, principles, and the end-to-end workflow
- Cross-links into the specification and kit
- Agent-friendly Markdown endpoints for every page

### 3. Specification Reader

**Purpose:** Publish the normative DWP standard in a readable form.

**Features:**
- Multilingual content collection (`spec/{en,es,pt,zh,…}/`, 17 active languages)
- The DWP workflow: plan folder structure, the task anatomy and its sections, validation gates, completion protocol, resume, the two mandatory final tasks, archetypes, and addons
- RFC-2119 normative language preserved (MUST / SHOULD / MAY)

### 4. Kit Catalog

**Purpose:** Catalog the installable assets for adopting DWP in a repository.

**Features:**
- Multilingual content collection (`kit/{en,es,pt,zh,…}/`, 17 active languages)
- Presets, adapters, and commands (`/dwp-create`, `/dwp-execute`, `/dwp-refine`, `/dwp-resume`, `/dwp-status`)
- Guidance for installing DWP into an existing repo
- Cross-links to the companion skill repo [`DailybotHQ/deepworkplan-skill`](https://github.com/DailybotHQ/deepworkplan-skill)
- **DeepWorkPlan Vim** — a terminal editor to review what coding agents changed, a separate optional product — has exactly **one official page: `/kit/vim`** (flagship MDX in 17 languages, with a verifiable installer section and two editorial figures). `/vim` is only a redirect alias to it. The page states what the product repository can back (command index, explorer, finder, side-by-side git review, no plan views since 2.0.0, consent-first installer shown as download, verify, run — never a pipe into a shell), says plainly that it is an optional addon of DWP v8 (never required), describes the separately pinned release (whose installer pins its own release), and never claims `vim.deepworkplan.com` is live. Linked from `/trust` (installer verification) and `/quickstart` (optional next step).

### 5. Adoption Page (`/quickstart`) and Adoption Prompt (`/init.md`)

**Purpose:** Give humans and agents a single canonical place to start adopting DWP.

**Features:**
- HTML page at `/quickstart` (in all 17 active languages) with a "Give this to your agent" handoff block and a numbered verify → install → onboard → local review/addons → plan/execute → verify-conformance sequence framed by the four narrative pillars
- A self-contained, copy-pasteable, English-only agent onboarding prompt at `/init.md` — a standalone static artifact (`public/init.md`), not a per-language content-collection page; it has no HTML sibling and is never redirected
- Permanent redirects from `/init`, `/setup`, and `/onboarding` (plus per-language variants) to `/quickstart`
- Stays in sync with the companion skill repo `DailybotHQ/deepworkplan-skill` and presents the four narrative pillars without making addons prerequisites

### 6. Compare and FAQ

**Purpose:** Help readers understand where Deep Work Plan fits among
spec-driven tools, agent workflow frameworks, vendor-native plan modes and the
broader AI-native SDLC conversation.

**Features:**
- `/compare` uses neutral capability values, official dated sources and an
  explicit honest-limits section; it is a map for choosing the right layer,
  not a ranking.
- `/faq` answers recurring questions about the methodology, validation gates,
  resumption, adoption and comparison, with `FAQPage` structured data.
- Both pages are available in every active language and have native Markdown
  mirrors at `/compare.md`, `/faq.md` and their localized forms.
- The site's product documentation links to Claude by Anthropic's [AI-Native
  SDLC Playbook](https://claude.com/blog/the-ai-native-sdlc-playbook), reviewed
  on 2026-09-10. That playbook describes a six-stage Plan, Design, Build, Test,
  Deploy and Maintain loop with committed artifacts between stages. DWP is
  positioned as the repository-native execution harness for the plan,
  verification, auditability and resumability concerns across agents; it does
  not claim to provide continuous model evals, production monitoring or the
  complete intent-to-incident lifecycle.

**Comparison content policy:** Each alternative is described first on its own
terms and linked to official documentation. Matrix cells use only “Built in,”
“Optional or via extension” and “Not in scope.” The page avoids evaluative
language, volatile counts, benchmark claims and token or cost percentages. It
shows the review date, states DWP's limits and invites corrections through the
website repository.

### 7. Agent-Friendly Markdown Endpoints (AEO)

**Purpose:** Make site content natively accessible to AI agents and LLMs.

**Features:**
- Native Markdown endpoints for every page (`.md` URLs), kept in sync via `pnpm run md:check`
- Content negotiation via `Accept: text/markdown` header (Cloudflare middleware)
- No HTML→Markdown conversion — original source is served without conversion residue; efficiency claims elsewhere use instruction bytes per flow and a stated measurement path
- Discovery via `llms.txt`, `llms-full.txt`, and `robots.txt`

**Technical details:** See [Markdown for Agents](aeo/MARKDOWN_FOR_AGENTS.md)

### 8. Multilingual Support

**Purpose:** Reach a broader audience at full parity.

**Languages:** 17 active languages, derived from `src/lib/translations/*.ts` file presence — English (default, `/`) plus es, pt, zh, ja, de, fr, ko, ru, it, tr, id, vi, hi, pl, uk, and th (each under `/{lang}/`). Adding a language requires no page-wrapper edits; see [I18N Guide](I18N_GUIDE.md).

**Implementation:**
- Single dynamic `[lang]` route tree serves every non-default language; the default language is served from the root (page-wrapper pattern, see [Architecture](ARCHITECTURE.md))
- `lang` prop passed to page components (page-wrapper pattern)
- Each language's content carries correct native diacritics and scripts (Spanish `ñ`/tildes/`¿`/`¡`, CJK full-width punctuation, Cyrillic, Thai, Devanagari, etc.)

## Design Principles

### Visual Design

1. **Serious and neutral** — Specification-grade, technical, restrained
2. **Dark mode support** — System-aware theme toggle with persistence
3. **Responsive** — Mobile-first design approach
4. **Consistent** — Unified palette and typography (see [Brand Guide](BRAND_GUIDE.md))

### Messaging Principles

1. **Neutral, not promotional** — Describe the methodology plainly; let the structure sell it
2. **Specification voice** — Precise, normative where appropriate; no hype or marketing superlatives
3. **Sentence-case headings, no exclamation marks** in body copy
4. **Clear next step** — Each page points to the most useful next destination (methodology → spec → kit)

### Color Palette & Typography

See **[Brand Guide](BRAND_GUIDE.md)** for the complete "Broadsheet" palette (warm paper + ink + oxblood accent), serif typography system, logo, and usage guidelines.

## Technical Requirements

### Performance

- **Static site generation** — pre-rendered HTML
- **Partial hydration** — JavaScript only where needed
- **Optimized assets** — compressed images, lazy loading
- **Budgets** — Lighthouse 90+, fast initial load

### SEO + AEO

- **Meta tags** — title, description, Open Graph, Twitter cards
- **Structured data** — JSON-LD per page
- **Sitemap** — auto-generated XML sitemap, multilingual
- **Agent endpoints** — Markdown parity for every page

### Accessibility

- **WCAG AA** — 4.5:1 contrast for normal text
- **Keyboard navigation** — full keyboard support
- **Screen readers** — proper ARIA labels and landmarks
- **Focus states** — visible focus indicators

### Browser Support

- Modern browsers (Chrome, Firefox, Safari, Edge)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Success Metrics

### Methodology Adoption

- Clarity: a first-time visitor understands what DWP is and who it is for within seconds
- Reach: the methodology, spec, and kit are each reachable in one click from the homepage
- Parity: every page exists and reads correctly in all 17 active languages

### Engagement

- Page views and unique visitors across methodology / spec / kit
- Time on page for the methodology and spec readers
- Agent-endpoint requests (Markdown / `Accept: text/markdown`)

### Technical Performance

- Lighthouse scores (target: 90+)
- Core Web Vitals (LCP, CLS, INP)
- Build times and bundle sizes

### Content Health

- Methodology / spec / kit pages in sync across all 17 active languages
- Markdown endpoint parity (`pnpm run md:check`) clean
- No placeholder content in shipped pages

## Constraints

### Technical

- **Static hosting** — Cloudflare Pages (no server-side runtime)
- **Bundle size** — minimize JavaScript payload; prefer static Astro over Svelte islands
- **Middleware allowlist** — new top-level routes must be added to `src/middleware.ts`

### Content

- **Language** — code and docs in English; site content multilingual (17 active languages)
- **Voice** — serious, neutral, technical throughout

## Deployment

### Hosting

- **Platform**: Cloudflare Pages
- **Domain**: deepworkplan.com
- **SSL**: provided by Cloudflare

### Process

1. Build with `pnpm run build`
2. Cloudflare serves the `dist/` folder from its global CDN
3. Deploy triggered on every push to `main`

## Related Documentation

- [Architecture](ARCHITECTURE.md) — Technical implementation
- [Ecosystem Context](ECOSYSTEM_CONTEXT.md) — The hub role: repositories, posture, release order
- [Development Commands](DEVELOPMENT_COMMANDS.md) — Build scripts
- [Standards](STANDARDS.md) — Coding conventions
- [Brand Guide](BRAND_GUIDE.md) — Visual identity
- [README](../README.md) — Project overview and quick start
