# Architecture Guide

This document describes the technical architecture of deepworkplan.com, the methodology-and-marketing site for the Deep Work Plan (DWP) methodology, built with Astro. The repository has a second role — the **DeepWorkPlan ecosystem hub** — described in [Ecosystem hub](#ecosystem-hub); the site architecture below never depends on it.

## High-Level Architecture

**Version and release note:** Historical provenance entries below describe the state on their recorded dates. For current ecosystem release pins, use `src/lib/ecosystem-pins.ts`; do not treat an older snapshot as install guidance. Stack versions are declared in `package.json`.

```
┌─────────────────────────────────────────────────────────────────┐
│                        deepworkplan.com                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Content    │  │  Components  │  │    Pages     │          │
│  │ Collections  │  │ .astro/.svelte│  │  (Routing)   │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
│         │                 │                 │                   │
│         └────────────┬────┴────────────────┘                   │
│                      │                                          │
│              ┌───────▼───────┐                                  │
│              │  Astro Build  │                                  │
│              │    (SSG)      │                                  │
│              └───────┬───────┘                                  │
│                      │                                          │
│              ┌───────▼───────┐                                  │
│              │ Static HTML   │                                  │
│              │  + Islands    │                                  │
│              └───────────────┘                                  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ Cloudflare Pages │
                    │   (Hosting)     │
                    └─────────────────┘
```

## Core Concepts

### Islands Architecture

Astro uses an "islands architecture" where:

1. **Static HTML** is generated at build time
2. **Interactive islands** (Svelte components) are hydrated on the client
3. **Zero JavaScript** by default - JS only loads for interactive parts

```astro
<!-- Static - no JS shipped -->
<Header />

<!-- Interactive island - JS hydrated -->
<SearchBar client:load />
```

### Build Process

```
Source Files → Astro Build → Static Output
    │                            │
    ├── .astro files            ├── HTML pages
    ├── .svelte files           ├── CSS bundles
    ├── .md/.mdx content        ├── JS chunks (islands only)
    └── assets                  └── Static assets
```

## Project Structure

### Source Directory (`src/`)

```
src/
├── components/              # Reusable UI components
│   ├── AnnouncementBar.astro # Reusable top-of-page announcement strip (toggle via ANNOUNCEMENT.enabled)
│   ├── BaseHead.astro       # <head> content (SEO, meta, hreflang, OG, JSON-LD)
│   ├── Footer.astro         # Site footer
│   ├── WebMcp.astro         # WebMCP progressive enhancement (agent-discoverable site map)
│   ├── FormattedDate.astro  # Date formatting (per-language)
│   ├── HeaderLink.astro     # Navigation link
│   │
│   ├── home/                # Homepage sections (rendered by HomePage.astro)
│   │   ├── Hero.astro                # Value proposition + copy-init.md CTA
│   │   ├── ActHumansSteer.astro      # Story Act I — Humans steer. Agents execute.
│   │   ├── ActPlanNoDrift.astro      # Story Act II — A plan agents can't drift from.
│   │   ├── ActDoneIsAContract.astro  # Story Act III — Done is a contract, not a vibe.
│   │   ├── ActRepoAsHarness.astro    # Story Act IV — The repository is the harness.
│   │   ├── Onboarding.astro          # Reasoning-based onboarding steps
│   │   ├── Quickstart.astro          # One-instruction quickstart
│   │   ├── Outcomes.astro            # What onboarding generates
│   │   ├── Agents.astro              # Supported coding agents
│   │   ├── Stacks.astro              # Stack presets
│   │   ├── Archetypes.astro          # Individual repo vs orchestrator hub
│   │   ├── Comparison.astro          # Methodology vs tool comparison table
│   │   ├── Origin.astro              # Origin quote
│   │   └── FinalCta.astro            # Closing call to action
│   │
│   ├── editorial/          # Editorial primitives (Kicker, Rule, Lead, Figure, Reference)
│   │
│   ├── vim/                # DeepWorkPlan Vim page building blocks, embedded in the kit MDX
│   │   └── VimInstall.astro        # Download → verify → run commands (no pipe into a shell) + copy button, consent callout, "inspect before you run" with the live installer SHA-256
│   │
│   ├── diagrams/           # Editorial Interactive Assets (see docs/DIAGRAM_COMPONENTS.md)
│   │   └── kit/                    # incl. VimCommandIndex.astro (SPC h h plate), VimInDwpLoop.astro (review panel + keep-or-discard keys beside the DWP loop) and KitEcosystem.astro (ecosystem plate on the kit index: methodology works alone, addons pinned to products)
│   │
│   ├── pages/              # Shared page components (*Page.astro, QuickstartPage, readers)
│   │   ├── ComparePage.astro       # Objective comparison and source notes
│   │   ├── CompareMatrix.astro     # Responsive capability matrix
│   │   └── FaqPage.astro           # Grouped FAQ with FAQPage JSON-LD
│   │
│   └── layout/
│       ├── Header.svelte        # Masthead navigation + inline hurricane-lamp theme toggle (desktop nav from the lg breakpoint, hamburger below)
│       └── MobileMenu.svelte    # Mobile nav menu (shown below lg)
│
├── content/                 # Content Collections (one folder per active language)
│   ├── methodology/         # Methodology docs (primary content)
│   │   ├── en/, es/, pt/, zh/, ja/, de/, fr/, ko/, ru/, it/, tr/, id/, vi/, hi/, pl/, uk/, th/   # 17 language folders
│   ├── spec/                # Readable specification (same 17 language folders)
│   ├── kit/                 # Kit catalog (same 17 language folders)
│   └── pages/               # Agent-friendly Markdown endpoints (same 17 language folders)
│
├── content.config.ts        # Collection schemas (methodology, spec, kit, pages); kit accepts an optional `software` block
├── env.d.ts                 # TypeScript environment
│
├── layouts/
│   ├── MainLayout.astro     # Base page layout (public site)
│   ├── InternalLayout.astro # Dev-only hub layout
│   └── ShowcaseLayout.astro # Dev-only design-system showcase layout
│
├── lib/                     # Utilities
│   ├── i18n.ts              # Centralized i18n config; getActiveLanguages() derived from translations/*.ts
│   ├── language-codes.ts    # Dependency-free LANGUAGE_CODES tuple (imported by i18n + astro.config)
│   ├── markdown-for-agents.ts  # Helpers for the agent-friendly .md endpoints
│   ├── vim-installer.ts     # Build-time facts about /vim/install.sh (SHA-256, size, lines) read via Vite ?raw; the download → verify → run install commands bound to that digest, and URLs
│   ├── vim-host.ts          # On vim.deepworkplan.com only: sends home and language-root links to https://deepworkplan.com (bundled into MainLayout's module script)
│   ├── software-schema.ts   # Optional kit `software` frontmatter (Zod) + buildSoftwareSchema() / combineJsonLd() for SoftwareApplication JSON-LD
│   ├── redirect-map.ts      # REDIRECT_PAIRS (per-language aliases, incl. vim -> kit/vim, vim.md -> kit/vim.md and kit/<example> -> examples/<example>) + ROOT_ONLY_REDIRECT_PAIRS
│   ├── analytics.ts         # Analytics helpers
│   ├── constances.ts        # Site constants
│   └── translations/        # Modular translation system (one file per active language)
│       ├── index.ts         # Public API barrel: getTranslations(), glob-loads <lang>.ts
│       ├── types.ts         # SiteTranslations interface + all sub-interfaces
│       └── en.ts, es.ts, pt.ts, zh.ts, ja.ts, de.ts, fr.ts, ko.ts, ru.ts, it.ts, tr.ts, id.ts, vi.ts, hi.ts, pl.ts, uk.ts, th.ts
│
├── pages/                   # File-based routing
│   ├── index.astro          # Home (default language: English)
│   ├── about.astro          # ~3-line wrapper passing lang="en"
│   ├── contact.astro
│   ├── developers.astro     # Agent & developer portal (+ [lang]/developers.astro)
│   ├── privacy.astro        # Privacy policy (+ [lang]/privacy.astro)
│   ├── examples/            # Reader index + [slug] + .md endpoint
│   ├── kit/                 # Reader index + [slug] + .md endpoint
│   ├── methodology/         # Reader index + [slug] + .md endpoint
│   ├── spec/                # Reader index + [slug] + .md endpoint
│   ├── quickstart/, init/   # Section + nested pages
│   ├── [lang]/              # Single dynamic tree serving ALL non-default languages
│   │   ├── index.astro      # Home (non-default langs); getStaticPaths from registry
│   │   ├── about.astro      # Same component, lang derived from Astro.params
│   │   ├── examples/, kit/, methodology/, spec/, quickstart/, init/
│   │   └── …
│   └── internal/            # Dev-only hub (excluded from production builds)
│
├── pages has NO api/ dir    # The agent API is static files (public/) + functions/ — see "Agent API"
├── functions/               # Cloudflare Pages Functions (edge): api/mcp.ts + _middleware.ts
├── middleware.ts            # Route allowlist (KNOWN_BASE_PATHS, derived KNOWN_ROOT_PATHS); see below
│
└── styles/
    └── global.css           # Global styles, Tailwind 4 @theme tokens, base browser-compat reset
```

## Ecosystem hub

Besides building the site, this repository is the **orchestrator hub** for the public DeepWorkPlan ecosystem (DWP archetype §3). The hub layer is deliberately separate from the site:

```
repositories/                 # git-ignored clones, one per ecosystem repository
├── README.md                 # tracked: navigation index (role, visibility, gate, AGENTS.md link)
├── manifest.json             # tracked: name, HTTPS URL, default branch, role, visibility, gate
└── <name>/                   # e.g. deepworkplan-skill/, deepworkplan-vim/ — never committed here
scripts/repositories.sh       # clone | status | pull | ls (bash 3.2, git, python3 stdlib)
tests/scripts/repositories.test.sh   # offline fixture tests for the sync script (CI: `public hygiene` job)
tests/unit/lib/hub-isolation.test.ts # pins that no site tool reads repositories/
```

- **Sync.** `scripts/repositories.sh` reads `repositories/manifest.json`; `clone` adds missing checkouts over HTTPS, `pull` fast-forwards only clean checkouts on their default branch, `status` reports branch, cleanliness and upstream distance. It never deletes, never touches a dirty or feature-branch checkout and never rewrites a remote.
- **Toolchain isolation.** `tsconfig.json` (`exclude`), the Vite dev watcher (`server.watch.ignored` in `astro.config.mjs`), Biome (`files.includes`) and Vitest (`test.exclude`) name `repositories/` explicitly; Tailwind's source scan and every repository script skip it through `.gitignore` and their `src/`-scoped walks; Cloudflare Pages publishes `dist/` only. `tests/unit/lib/hub-isolation.test.ts` fails if any of that regresses.
- **Boundaries and process.** Work for an ecosystem repository is committed inside its clone, never from the hub root; cross-repository work runs as an orchestrator plan whose children live in `repositories/<name>/.dwp/plans/`. See [Ecosystem Context](ECOSYSTEM_CONTEXT.md) and [Cross-Project Standards](CROSS_PROJECT_STANDARDS.md).

## Component Architecture

### Component Types

| Type | Extension | Rendering | Use Case |
|------|-----------|-----------|----------|
| Astro | `.astro` | Build-time (static) | Layouts, static content |
| Svelte | `.svelte` | Client-side (hydrated) | Interactive UI |

### Astro Component Structure

```astro
---
// Component Script (server-side, build-time)
import { getCollection } from 'astro:content';

// Props interface
interface Props {
  title: string;
  lang: 'en' | 'es';
  limit?: number;
}

// Destructure with defaults
const { title, lang, limit = 5 } = Astro.props;

// Data fetching (runs at build time)
const allDocs = await getCollection('methodology', ({ data }) => data.lang === lang);
const docs = allDocs
  .sort((a, b) => a.data.order - b.data.order)
  .slice(0, limit);
---

<!-- Component Template (HTML) -->
<section class="py-12">
  <h2 class="text-3xl font-bold mb-8">{title}</h2>
  <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
    {docs.map((doc) => (
      <a href={`/methodology/${doc.id}`} class="reader-card">
        <h3>{doc.data.title}</h3>
        <p>{doc.data.description}</p>
      </a>
    ))}
  </div>
</section>

<style>
  /* Scoped CSS (optional) */
  section {
    max-width: 1200px;
    margin: 0 auto;
  }
</style>
```

### Svelte Component Structure

```svelte
<script lang="ts">
  // Imports
  import { onMount } from 'svelte';
  import type { CollectionEntry } from 'astro:content';

  // Props (Svelte 5 runes)
  interface Props {
    doc: CollectionEntry<'methodology'>;
  }
  let { doc }: Props = $props();

  // State
  let isHovered = $state(false);

  // Derived values
  let summary = $derived(doc.data.summary ?? doc.data.description);
</script>

<article
  class="card"
  class:hovered={isHovered}
  onmouseenter={() => isHovered = true}
  onmouseleave={() => isHovered = false}
>
  <h3>{doc.data.title}</h3>
  <p>{summary}</p>
</article>

<style>
  .card {
    padding: 1rem;
    border-radius: 0.5rem;
    transition: transform 0.2s;
  }
  .hovered {
    transform: translateY(-4px);
  }
</style>
```

### Hydration Directives

Control when Svelte components load JavaScript:

| Directive | Behavior | Use Case |
|-----------|----------|----------|
| `client:load` | Hydrate immediately | Critical interactivity |
| `client:visible` | Hydrate when in viewport | Below-fold content |
| `client:idle` | Hydrate when browser idle | Low-priority |
| `client:media` | Hydrate on media query | Responsive features |
| (none) | No hydration | Static rendering |

```astro
<!-- Header needs immediate interactivity (includes the inline hurricane-lamp theme toggle) -->
<Header client:load lang={lang} />

<!-- Mobile menu can wait until visible -->
<MobileMenu client:visible lang={lang} />
```

Note: the standalone `ThemeToggle.astro` component has been removed. The theme toggle is now a hurricane-lamp `<button>` inline in `src/components/layout/Header.svelte`; it ships as part of the masthead and inherits the Header's `client:load` directive.

## Content Collections

### Schema Definition

```typescript
// src/content.config.ts
import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const methodology = defineCollection({
  loader: glob({ base: './src/content/methodology', pattern: '**/*.md' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    order: z.number(),
    lang: z.enum(['en', 'es']),
    summary: z.string().optional(),
    icon: z.string().optional(),
  }),
});

const spec = defineCollection({
  loader: glob({ base: './src/content/spec', pattern: '**/*.md' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    order: z.number(),
    lang: z.enum(['en', 'es']),
    section: z.string().optional(),
  }),
});

const kit = defineCollection({
  loader: glob({ base: './src/content/kit', pattern: '**/*.md' }),
  schema: z
    .object({
      title: z.string(),
      description: z.string(),
      kind: z.enum(['command', 'adapter', 'preset', 'example', 'addon']),
      lang: z.enum(['en', 'es']),
      order: z.number().optional(),
    })
    .loose(),
});

const pages = defineCollection({
  loader: glob({
    base: './src/content/pages',
    pattern: '**/*.md',
    generateId: ({ entry }) => entry.replace(/\.md$/, ''),
  }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    lastUpdated: z.coerce.date().optional(),
  }),
});

export const collections = { pages, methodology, spec, kit };
```

### Querying Content

```typescript
import { getCollection } from 'astro:content';

// Get all methodology docs
const allDocs = await getCollection('methodology');

// Filter by language
const enDocs = await getCollection('methodology', ({ data }) =>
  data.lang === 'en'
);

// Sort by order
const orderedDocs = enDocs.sort(
  (a, b) => a.data.order - b.data.order
);

// Filter the kit catalog by kind
const presets = await getCollection('kit', ({ data }) =>
  data.lang === 'en' && data.kind === 'preset'
);
```

### Content File Structure

Methodology, spec, and kit content is split by language folder. Slugs are in English on both
languages; localized versions of a document share the same English slug.

```
src/content/
├── methodology/
│   ├── en/                              # English docs
│   │   ├── what-is-dwp.md
│   │   ├── adopting-dwp.md
│   │   └── ...
│   └── es/                              # Spanish docs (matching slugs)
│       ├── what-is-dwp.md
│       ├── adopting-dwp.md
│       └── ...
├── spec/
│   ├── en/
│   └── es/
├── kit/
│   ├── en/
│   └── es/
└── pages/
    ├── en/                              # Agent-friendly .md endpoints
    └── es/
```

## Routing System

### File-Based Routing

```
src/pages/
├── index.astro          → /
├── about.astro          → /about
├── contact.astro        → /contact
├── examples.astro       → /examples
├── compare.astro        → /compare
├── faq.astro            → /faq
├── (no vim.astro)        /vim and /vim.md 301 to /kit/vim (REDIRECT_PAIRS); DeepWorkPlan Vim is documented once, at /kit/vim; /vim/install.sh is a static file
├── quickstart/           → /quickstart (canonical adoption page; /init, /setup, /onboarding 301 here)
├── methodology/
│   ├── index.astro      → /methodology
│   ├── [slug].astro     → /methodology/what-is-dwp
│   └── [page].md.ts     → /methodology/what-is-dwp.md
├── spec/                → /spec, /spec/[slug], /spec/[page].md
├── kit/                 → /kit, /kit/[slug], /kit/[page].md
└── es/
    └── ...              → Spanish mirror (/es/...)
```

### Dynamic Routes

```astro
---
// src/pages/methodology/[slug].astro
import { getCollection, render } from 'astro:content';
import MainLayout from '@/layouts/MainLayout.astro';

// Generate static paths at build time (English docs)
export async function getStaticPaths() {
  const docs = await getCollection('methodology', ({ data }) => data.lang === 'en');
  return docs.map((doc) => ({
    params: { slug: doc.id },
    props: { doc },
  }));
}

const { doc } = Astro.props;
const { Content } = await render(doc);
---

<MainLayout lang="en" title={doc.data.title} description={doc.data.description}>
  <article>
    <h1>{doc.data.title}</h1>
    <Content />
  </article>
</MainLayout>
```

### Middleware Allowlist (CRITICAL)

`src/middleware.ts` enforces an **allowlist** of single-segment top-level paths. Any single-segment URL not in the set is rewritten to `/404` — **even if the file exists at `src/pages/<name>/index.astro`**. The allowlist is **derived** from one hand-edited set plus the language registry, so adding a new language requires no middleware edit at all:

- `KNOWN_BASE_PATHS` — per-language page slugs (e.g. `about`, `contact`, `compare`, `faq`, `methodology`, `spec`, `kit`, `examples`, `quickstart`, `init`, `trust`, `developers`, `vim`, `privacy`, `setup`, `onboarding`, `docs`). These exist for **every** language: at the root for the default language and under `/<lang>/<slug>` for every other active language. ONE place, covers all languages. (`init`/`setup`/`onboarding` redirect to `/quickstart`, the single canonical adoption page; `docs` redirects to `/developers`; `vim` redirects to `/kit/vim`. `/init.md` itself is a standalone static file — `public/init.md` — never redirected, no HTML sibling, English-only.)
- `ROOT_ONLY_PATHS` — non-per-language paths (`api`, `internal`, `404`, `favicon.ico`, `favicon.svg`, `sitemap-index.xml`).
- `PREFIXED_LANGUAGES` — active non-default language codes (`es`, `pt`, `zh`, …), derived from `getActiveNonDefaultLanguages()` in `src/lib/i18n.ts`. These are the valid single-segment language roots (`/es`, `/pt`, …).
- `KNOWN_ROOT_PATHS` — derived union of the three sets above (`KNOWN_BASE_PATHS` ∪ `ROOT_ONLY_PATHS` ∪ `PREFIXED_LANGUAGES`).

**Why it matters when adding a new page:**

When you add a new top-level page (e.g. `/guides`, `/foo`), you only edit ONE place: add `'<name>'` to `KNOWN_BASE_PATHS`. That single entry covers `/foo`, `/es/foo`, `/pt/foo`, `/zh/foo`, … automatically.

**Symptoms of forgetting:**

| URL | Result | Explanation |
|-----|--------|-------------|
| `/<name>` | 404 | Single segment, not in `KNOWN_ROOT_PATHS` → middleware rewrites to /404 |
| `/<lang>/<name>` | 404 | `lang` is a prefixed-language root but `name` is not in `KNOWN_BASE_PATHS` |
| `/<name>/sub-path` | 200 | Multi-segment, allowlist rule does not apply |
| `/<name>/index.html` | 200 | Path contains `.`, middleware skips the check |

**The smoking gun:** dev server logs show `[404] (rewrite) /<name>` — the `(rewrite)` literal is the marker. It comes from `context.rewrite()` in the middleware, NOT from Astro's router. Do NOT debug Astro routing, file-system caches, or `[...slug]` vs `[slug]` before checking this allowlist first.

The bypass conditions (path contains `.` or starts with `/_astro/`, `/__vite`, `/@`) exist to let assets, HMR, and build artifacts through.

**Adoption page `/quickstart` and adoption prompt `/init.md`.** The canonical adoption surface lives at `/quickstart` (default language) and `/<lang>/quickstart` for every other active language (`/es/quickstart`, `/pt/quickstart`, `/zh/quickstart`, …), served by `QuickstartPage.astro` + the page-wrapper pattern. `quickstart` is present in `KNOWN_BASE_PATHS`, so it works in every language without a per-language allowlist edit. Its companion agent prompt is published at the **canonical English-only, standalone** URL `/init.md` (regardless of which locale a user is browsing) — a plain static file at `public/init.md`, not a content-collection page: it has no HTML sibling and is never redirected. See `CANONICAL_INIT_MD_PATH` and `getCanonicalInitMarkdown()` in `src/lib/i18n.ts` / `src/lib/init-prompt.ts`. `/init`, `/setup`, and `/onboarding` (plus their `/<lang>/` variants) are permanent 301 redirects to `/quickstart`, configured in `astro.config.mjs`; the redirect source paths are also in `KNOWN_BASE_PATHS`.

**Kit examples: one page each, under `/examples`.** Kit entries of kind `example` are rendered only by `src/pages/examples/[slug].astro` (and `[lang]`); the four kit routes skip them, and `/kit/<example>` plus its `.md` twin 301 to `/examples/<example>` in every language through `REDIRECT_PAIRS` (`tests/unit/lib/redirects.test.ts`).

**DeepWorkPlan Vim: one official page per addon.** Vim is documented **once**, as a kit addon at `/kit/vim` (and `/<lang>/kit/vim`): `src/content/kit/<lang>/vim.mdx` ×17, embedding `VimInstall` (`src/components/vim/`) and the two figures `VimCommandIndex` and `VimInDwpLoop` (`src/components/diagrams/kit/`). There is no standalone `/vim` page: `/vim` and `/vim.md` (and the language-prefixed forms) are 301 aliases to `/kit/vim` and `/kit/vim.md` through `REDIRECT_PAIRS`, and `vim` stays in `KNOWN_BASE_PATHS` as a redirect source. The installer is the static file `public/vim/install.sh`, served at `/vim/install.sh` with a pinned `Content-Type` (`public/_headers`) and aliased from the apex `/install.sh` (and its checksum from `/install.sh.sha256`) by `ROOT_ONLY_REDIRECT_PAIRS`; it is a byte-identical copy of `install.sh` at the product release named by `VIM_INSTALLER_TAG` (`v2.0.1`, the pin in `src/lib/ecosystem-pins.ts`, served with its `install.sh.sha256`, SHA-256 `VIM_INSTALLER_TAG_SHA256` in `src/lib/vim-installer.ts`, pinned by `tests/unit/lib/vim-installer.test.ts`) and is never edited here — a new release is re-copied and both constants move together. Its SHA-256, size and line count shown on the page are computed at build time from those exact bytes (`src/lib/vim-installer.ts`). The page's `SoftwareApplication` structured data comes from the kit `software` frontmatter (`src/lib/software-schema.ts`) and is merged with the page's `TechArticle` in one JSON-LD `@graph`. Every statement about the product must trace to the product repository (the Vim claims ledger of PLAN_002_vim_flagship_official_page): the editor is a separate product, offered as the optional `vim` addon of DWP v8 (never required), the page describes release `v2.0.1` (whose installer pins its own release; `--version` / `DWP_VIM_VERSION` choose an exact version, a `>=` floor or `latest`, and `DWP_VIM_REF` a branch or commit) and shows the install as download, verify, run — never a pipe into a shell, and no copy claims `vim.deepworkplan.com` is live. Claims for the v7 refresh trace to `PLAN_004_v7_kit_pages_and_vendor`'s `V7_CLAIMS_LEDGER.md` (rows C-39–C-50).

## Agent API

The site has **no Astro API routes** (`src/pages/api/` does not exist). The agent/developer API is a read-only, zero-auth surface built from two layers, all described by the OpenAPI spec at `public/openapi.json` (see `/developers`):

### Static machine-readable layer (`public/`)

| Path | Purpose |
|------|---------|
| `/openapi.json` | OpenAPI 3.1 spec of the whole agent API (version-stamped by `scripts/stamp-versions.mjs` in `prebuild`) |
| `/api/health.json` | Static health marker |
| `/llms.txt`, `/llms-full.txt` | LLM guidance indexes (hand-authored; include the When-to-use section) |
| `/.well-known/*` | ai-catalog.json (ARD agentmap), api-catalog (RFC 9727), mcp.json (MCP manifest), mcp/server-card.json, agent-skills/index.json (generated by prebuild), security.txt, dwp.json, oauth stubs |
| `/{page}.md`, `/{lang}/{page}.md` | Per-page Markdown mirrors, prerendered from the `pages` collection (`[page].md.ts` routes) |

### Cloudflare Pages Functions layer (`functions/`)

| File | Responsibility |
|------|----------------|
| `functions/api/mcp.ts` | Stateless MCP server at `/api/mcp` (Streamable HTTP, JSON-RPC 2.0: `initialize`, `ping`, `tools/list`, `tools/call`; tools `get_init_prompt`, `list_site_sections`, `read_page`). Thin adapter — all protocol logic lives in `src/lib/mcp/` (unit-tested; Astro-import-free because the Functions runtime is a CF Worker that cannot bundle `astro:content` or the `@/` alias — use relative imports) |
| `functions/_middleware.ts` | (1) robots.txt Lighthouse rewrite, (2) `Accept: text/markdown` content negotiation, (2b) `Accept: application/json` content negotiation — a typed JSON envelope for page mirrors (`src/lib/json-envelope.ts`; Markdown still wins when both are accepted), (3) AI-bot analytics to Umami, (4) **agent-friendly errors**: unknown `/api/*` paths get structured JSON errors (`src/lib/agent-recovery.ts`), and Markdown-negotiating clients that hit a 404 get a Markdown recovery body — an extension-bearing unknown path (e.g. `/nope.json`) is also admitted when the client explicitly sends `text/markdown` or `application/json`; every 404 (API JSON, Markdown body, and the HTML passthrough alike) carries a recovery `Link` header (`recoveryLinkHeaders`) pointing at the sitemap, llms.txt, and `/developers` |

Notes:

- `public/_headers` applies **only to static assets** — the MCP Function sets its own CORS/protocol headers.
- `robots.txt` allows `/api/` (the namespace exists for agents) and disallows `/internal/` as defense-in-depth.
- `/docs` (and `/<lang>/docs`) redirect to `/developers` via `astro.config.mjs` (`docsRedirects`, same pattern as `adoptionRedirects`); `docs` sits in `KNOWN_BASE_PATHS`.
- Adding a JSON artifact? Prefer a static file in `public/` + an entry in `openapi.json`, `.well-known/api-catalog`, and `ai-catalog.json` so the surface stays discoverable.

## Layout System

### MainLayout

All pages wrap content in `MainLayout`:

```astro
---
// src/layouts/MainLayout.astro
import '@/styles/global.css';
import BaseHead from '@/components/BaseHead.astro';
import Footer from '@/components/Footer.astro';
import Header from '@/components/layout/Header.svelte';

interface Props {
  lang: string;
  title: string;
  description: string;
}

const { lang, title, description } = Astro.props;
---

<html lang={lang}>
  <head>
    <BaseHead title={title} description={description} />
    <slot name="head" />
    <script is:inline>(function(){var t=localStorage.getItem('theme');if(!t)t=window.matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';if(t==='dark')document.documentElement.classList.add('dark');else document.documentElement.classList.remove('dark');})();</script>
  </head>
  <body class="bg-white dark:bg-gray-900 text-gray-900 dark:text-gray-100">
    <Header client:load lang={lang} />
    <main class="min-h-screen">
      <slot />
    </main>
    <Footer lang={lang} />
  </body>
</html>
```

### Usage via Page Wrapper Pattern

Content pages **do not** import `MainLayout` directly. Instead, they use the Page wrapper pattern:

1. A **shared page component** in `src/components/pages/*Page.astro` handles `MainLayout` internally
2. **Thin page wrappers** in `src/pages/` are 3-line files that only set the language

**Shared component** (`src/components/pages/AboutPage.astro`):

```astro
---
import MainLayout from '@/layouts/MainLayout.astro';
import { getTranslations } from '@/lib/translations';
import type { Language } from '@/lib/i18n';

interface Props { lang: Language; }
const { lang } = Astro.props;
const t = getTranslations(lang);
---

<MainLayout lang={lang} title={t.aboutPage.title} description={t.aboutPage.description}>
  <section class="py-12">
    <h1>{t.aboutPage.title}</h1>
    <!-- Content using t.* for text -->
  </section>
</MainLayout>
```

**Page wrapper** (`src/pages/about.astro`):

```astro
---
import AboutPage from '@/components/pages/AboutPage.astro';
---
<AboutPage lang="en" />
```

This ensures one source of truth per page, with `MainLayout` managed inside the component.

## Styling Architecture

### Tailwind CSS v4

Configuration in `tailwind.config.mjs`:

```javascript
export default {
  darkMode: 'class',
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      // Custom theme extensions
    },
  },
  plugins: [require('@tailwindcss/typography')],
};
```

### Global Styles

```css
/* src/styles/global.css */
@import 'tailwindcss';

@theme {
  --color-paper: #f7f4ec; /* Warm newsprint paper (light bg) */
  --color-ink: #1b1a17; /* Warm near-black ink (body text) */
  --color-main: #14140f; /* Branded / dark surfaces (masthead) */
  --color-secondary: #7a1f1f; /* Restrained oxblood accent */
  --font-serif: "Newsreader", Georgia, serif; /* Serif display + body */
  --font-sans: "Atkinson", system-ui, sans-serif; /* Legible fallback */
  --font-mono: ui-monospace, monospace;
}

/* Global utilities */
.main-container {
  @apply max-w-7xl mx-auto px-4 sm:px-6 lg:px-8;
}
```

### Editorial design system

The site uses the "Broadsheet" editorial system — serif-led, warm paper, ink type, hairline rules, and a
single restrained oxblood accent. `@theme` defines `--font-serif` (a self-contained system serif stack used
for both headings and body), `--font-sans` (Atkinson Hyperlegible fallback), and `--font-mono`, mapped to
Tailwind's `font-serif` / `font-sans` / `font-mono` utilities. `global.css` also adds editorial utilities
(`.font-display`, `.kicker`, `.lead`, `.drop-cap`, `.fig-caption`, `.reference-item`, `.nums-tabular`,
`.main-container`). Reusable primitives live in **`src/components/editorial/`**: `Kicker.astro`,
`Rule.astro`, `Lead.astro`, `Figure.astro`, and `Reference.astro` — all dark-mode aware and WCAG AA. The
header (`Header.svelte`) renders as a newspaper masthead with a hairline rule. See the
[Brand Guide](BRAND_GUIDE.md) for the full palette and type system.

### Dark Mode

Class-based dark mode with theme persistence:

```javascript
// Inlined in MainLayout.astro (no external file)
var t = localStorage.getItem('theme');
if (!t) t = window.matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light';
if (t === 'dark') document.documentElement.classList.add('dark');
else document.documentElement.classList.remove('dark');
```

## Internationalization

The site is multilingual-ready (currently English/Spanish) using a centralized i18n configuration module and translation system. The architecture supports N languages with zero changes to components or utilities.

### i18n Configuration (`src/lib/i18n.ts`)

The centralized i18n module contains:
- `Language` type — union of all supported language codes
- `LANGUAGES` registry — config per language (name, locale, URL prefix, flag)
- Utility functions — `getUrlPrefix()`, `getDateLocale()`, `getOGLocale()`, `getLocalizedUrl()`, `getAlternateUrls()`, `stripLangPrefix()`, etc.

### Page Wrapper Pattern

All content pages use the **Page wrapper pattern** to eliminate duplication across languages. Each `*Page.astro` component handles `MainLayout`, translations, and SEO metadata internally. Page files in `src/pages/` are ultra-minimal 3-line wrappers that only set the language.

```
src/components/pages/           # Shared page components (handle MainLayout internally)
├── HomePage.astro              # Receives lang prop, wraps in MainLayout
├── AboutPage.astro
├── ContactPage.astro
├── ExamplesPage.astro
├── QuickstartPage.astro        # Canonical adoption page (/init, /setup, /onboarding redirect here)
└── ...                         # Methodology / spec / kit readers

src/pages/                      # Thin routing wrappers (3 lines each)
├── index.astro                 # <HomePage lang="en" />
├── about.astro                 # <AboutPage lang="en" />
├── contact.astro               # <ContactPage lang="en" />
└── es/
    ├── index.astro             # <HomePage lang="es" />
    ├── about.astro             # <AboutPage lang="es" />
    └── contact.astro           # <ContactPage lang="es" />
```

**Key rules:**
- Page components handle `MainLayout` internally — wrappers never import `MainLayout`
- The `lang` prop is passed as a string literal (`"en"`, `"es"`), not a variable
- For a new page: create 1 `*Page.astro` component + N thin wrappers (one per language)
- Benefits: DRY, scalable to N languages, content changes in a single file

### Route Structure

```
src/pages/
├── index.astro          # English (default)
├── about.astro
├── contact.astro
├── methodology/         # English methodology/spec/kit readers
├── spec/
├── kit/
└── es/
    ├── index.astro      # Spanish
    ├── about.astro
    ├── contact.astro
    ├── methodology/     # Spanish readers
    ├── spec/
    └── kit/
```

### Translation System

All UI strings are centralized in `src/lib/translations/`. The translation system is modular with separate files for each language:

**Directory Structure:**
```
src/lib/translations/
├── index.ts    # Public API barrel: getTranslations(), re-exports
├── types.ts    # SiteTranslations interface + all sub-interfaces
├── en.ts       # English translations
└── es.ts       # Spanish translations
```

**Usage in page components** (`src/components/pages/*Page.astro`):

```astro
---
import MainLayout from '@/layouts/MainLayout.astro';
import { getTranslations } from '@/lib/translations';
import type { Language } from '@/lib/i18n';

interface Props { lang: Language; }
const { lang } = Astro.props;
const t = getTranslations(lang);
---
<MainLayout lang={lang} title={t.methodologyPage.meta.title} description={t.methodologyPage.meta.description}>
  <!-- Content using t.* for all user-visible text -->
</MainLayout>
```

Page wrappers in `src/pages/` never use translations directly — they just pass `lang`.

**Adding a new language:**

1. Create `src/lib/translations/{lang}.ts` exporting a `SiteTranslations` object
2. Import it in `src/lib/translations/index.ts` and add to the `translations` record
3. Update the `Language` type in `src/lib/i18n.ts`

**Adding new translation keys:**

1. Add the new interface field to `src/lib/translations/types.ts` (if needed)
2. Add translations to **every** locale file under `src/lib/translations/` (en.ts, es.ts, pt.ts, zh.ts, …)
3. Run `pnpm run i18n:check` to verify parity
4. Use the new key via `getTranslations(lang)` in components

### Localized Content Collections

Methodology, spec, and kit content is split by language folder; localized versions of a
document share the same English slug:

```
src/content/methodology/
├── en/    # English docs
└── es/    # Spanish docs (matching slugs)
```

## Dogfooding DWP

This repository runs on the methodology it documents.

- **Vendored, repo-adapted `deepworkplan` skill.** The official DeepWorkPlan skill lives under `.agents/skills/deepworkplan/` and is **tracked in git**. It is adapted to this repository (kit wiring, onboarded conventions) and is **not** overwritten by the release dogfood step — update it only via an explicit, reviewed change that re-adapts it. A committed `skills-lock.json` records the install provenance.
- **Auto-refreshed addon skills.** `.agents/skills/dailybot/` and `.agents/skills/ai-diff-reviewer/` are also vendored and tracked. [`release_and_publish.yml`](../.github/workflows/release_and_publish.yml) Step 1a refreshes **only those two** to their latest upstream tags on every website release. See [Vendored agent skills](#vendored-agent-skills).
- **Thin command delegators.** The committed `dwp-*` commands (`/dwp-create`, `/dwp-execute`, `/dwp-refine`, `/dwp-resume`, `/dwp-status`) are ~20-line delegators that read the installed skill's sub-skills and follow them — no embedded logic in the command files themselves.
- **The author sub-skill.** `/skill-create` and `/agent-create` are thin delegators to the skill's **author** sub-skill, which grows the repository's own skills, agents, and commands and keeps the `.agents/docs/` catalog in sync.
- **The dependency-upgrade add-on.** `/lib-upgrade` delegates to the opt-in **dependency-upgrade** add-on, which reasons about the actual package manager (pnpm here) and upgrades in validated, revertible batches.
- **`.dwp/` output.** All Deep Work Plan working state (plans) lives in the gitignored `.dwp/` directory (`.dwp/plans/`) — Lite and Full plans alike; there is no separate draft artifact. The legacy homegrown command engine has been retired in favor of the installed skill.

### The `.agents/` directory

The `.agents/` directory is the **canonical, cross-agent home** for everything that defines how AI assistants behave in this repo: skills, slash commands, agent definitions, internal documentation, and settings. The same content is consumed by Claude Code, Cursor AI, OpenAI Codex, Gemini, and any other coding agent that picks up local skills/commands.

```
.agents/
├── agents/        # Agent definitions (architect, executor, reviewer, ...)
├── commands/      # Slash commands (commit, pr, branch, dwp-*, ...)
├── skills/        # Skill procedures (fix-lint, translate-sync, ...)
├── docs/          # Catalogs and references (skills_agents_catalog.md, COMMANDS_REFERENCE.md)
├── README.md      # Conventions for authoring skills, agents, and commands
├── settings.json           # Claude Code env (env vars, experimental flags)
└── settings.local.json     # Claude Code local permissions (git-tracked)
```

**Backward compatibility — `.claude/` and `.cursor/` symlinks:**

Claude Code historically reads from `.claude/` and Cursor from `.cursor/` at the repo root. To keep both working without duplicating files, **both are symlinks to `.agents`**:

```bash
ls -la .claude .cursor
# .claude -> .agents
# .cursor -> .agents
```

This means every `.claude/...` or `.cursor/...` path (e.g., `.claude/skills/foo/SKILL.md`, `.cursor/hooks.json`) resolves transparently to `.agents/`. No tool, hook, or settings file needs to change for either agent to keep working.

**Authoring rules (all agents):**

- Use `.agents/...` as the canonical path in **all new documentation, prompts, and skill/command files**. Do not write `.claude/...` or `.cursor/...` in new content.
- Do not edit files via the `.claude/` or `.cursor/` symlinks — edit the real files under `.agents/`.
- Settings files (`settings.json`, `settings.local.json`) are Claude Code-specific but live in `.agents/` for symmetry. They're a no-op for other agents.
- The `.agents/README.md` documents how to add new skills, commands, and agents.

**Why the rename?** The `.agents/` name signals that the folder is shared across agents, matching the project-level `AGENTS.md` convention (which is itself the canonical file that `CLAUDE.md` symlinks to). It avoids implying that the contents are Claude-only.

### Vendored agent skills

Addons auto-refresh; `deepworkplan` is repo-adapted.

`.agents/skills/deepworkplan/`, `.agents/skills/dailybot/`, `.agents/skills/ai-diff-reviewer/`, and `.agents/skills/herdr-peers/` are **vendored copies** tracked in git and pinned via `skills-lock.json`. They are managed differently on purpose:

| Skill | Upstream | Release auto-refresh | Why |
|-------|----------|----------------------|-----|
| `deepworkplan` | `DailybotHQ/deepworkplan-skill` | **No** | Repo-adapted DWP kit — blind reinstall would overwrite local adaptation. Update only via an explicit, reviewed change that re-adapts the skill to this repository. |
| `dailybot` | `DailybotHQ/agent-skill` | **Yes** | Addon — safe to pin to latest upstream on every website release. |
| `ai-diff-reviewer` | `DailybotHQ/ai-diff-reviewer` | **Yes** | Addon — safe to pin to latest upstream on every website release. |
| `herdr-peers` | `DailybotHQ/herdr-peers` | **No** | Ecosystem addon pinned by tag — moves only with the herdr-peers pin in `src/lib/ecosystem-pins.ts` (`npx --yes skills add https://github.com/DailybotHQ/herdr-peers/tree/<tag> --skill herdr-peers -y`, release `SHA256SUMS` verified). |

**How refresh works, in one paragraph.** [`release_and_publish.yml`](../.github/workflows/release_and_publish.yml) Step 1a fires on every merge to `main`, resolves the latest upstream tag of the two addon skills, installs only those that moved with `npx --yes skills@1.11.0 add https://github.com/<repo>/tree/<tag> --skill <name> -y` (both yes flags are required in a non-TTY runner; skills 1.11.0 removed `--force` and overwrites by default), asserts that the installed version equals the requested tag, and commits the result alongside the version bump. A failed install or a version mismatch **fails the release**; a transient `gh` blip skips only that skill. Refresh is release-driven, never scheduled.

**Editing policy.**
- **Do not** hand-edit `.agents/skills/dailybot/` or `.agents/skills/ai-diff-reviewer/` — the next release overwrites those edits. Contribute upstream instead.
- **Do** treat `.agents/skills/deepworkplan/` as repo-adapted: changes there must be intentional and reviewed, contributed upstream first, then re-adapted deliberately.

**Current vendored provenance (2026-12-24, DWP 8.0.0):** the `deepworkplan` copy moves to the stable upstream release **`v8.2.0`** (tag commit `a2971a5`; it supports the media commands and `ak run --resume` of coding-agents-kit 1.8.0, media asks through herdr-peers 2.6.0 and DeepWorkPlan Vim 2, and an installed addon product with an unsupported interface now gives its warning also for `vim` and `devcontainer`), installed with `npx --yes skills@1.11.0 add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.2.0 --skill deepworkplan -y`; all 194 files are byte-identical to the release `SHA256SUMS` (digest `03cc8031b4a0110a1e882abb8ca55a137e9b1380346cb7348553a20d98c240a1`) and no extra file is present. The published schemas are unchanged. Its descriptors name herdr-peers 2.6.0, coding-agents-kit 1.8.0, devcontainer-kit 1.6.0, deepworkplan-vim 2.0.1, Dailybot 3.25.7 and AI Diff Reviewer 3.4.5, exactly the releases the site pins. The four releases it moved, each checked against its `SHA256SUMS`: coding-agents-kit `v1.8.0` (tag commit `4e7b6cc`, digest `9bdced6b…`; interface 1), herdr-peers `v2.6.0` (tag commit `3f8d0b8`, digest `d743cc6e…`; protocol 2), deepworkplan-vim `v2.0.1` (tag commit `5a50117`, digest `7a51432d…`; interface 2, a new editor under the MIT license without plan views) and devcontainer-kit `v1.6.0` (tag commit `950fffa`, digest `3dfbd19d…`; interface 2). The vendored `herdr-peers` copy moves to `v2.6.0`, installed with `npx --yes skills@1.11.0 add https://github.com/DailybotHQ/herdr-peers/tree/v2.6.0 --skill herdr-peers -y`; its 41 skill files are identical to the tag. `public/vim/install.sh` is the v2.0.1 release asset (sha256 `b4343d15…`). This repository's own dev container was not re-rendered or rebuilt in this change. The vendored AI Diff Reviewer (`v3.4.5`) and Dailybot (`v3.25.7`) copies are unchanged.

**Previous vendored provenance (2026-12-17, DWP 8.0.0):** the `deepworkplan` copy moves to the stable upstream release **`v8.1.8`** (tag commit `eb6488e`; 8.1.6 closes verification gaps — `ledger.py gate` records observed evidence only for the check a criterion's `gate_intent` declares, a v8 plan is never reported finished while its Final Review is owed (the additive `final_review` field of `dwp-next-action/v1`; `loop.sh` exits 7 while it is owed), `materialize` of a v8 contract requires `analysis_results/HUMAN_NOTE.md`, and the portability claims state their evidence level — and its release automation installs with `skills@1.11.0` without `--force`; 8.1.7 moves the agentkit, devcontainer and Dailybot descriptors; 8.1.8 moves the herdr, AI Diff Reviewer, agentkit and devcontainer descriptors to the releases below and changes nothing else), installed with `npx --yes skills@1.11.0 add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.1.8 --skill deepworkplan -y` (skills 1.11.0 rejects `--force` and overwrites by default); all 194 files are byte-identical to the release `SHA256SUMS` (digest `64021234266f0c38e8781ba2725003d44126b742a94c27e026316cef06f78efa`) and no extra file is present. The command templates are unchanged, so the delegators need no refresh. Its descriptors name herdr-peers 2.4.3, coding-agents-kit 1.7.1, devcontainer-kit 1.5.3, deepworkplan-vim 1.1.4, Dailybot 3.25.7 and AI Diff Reviewer 3.4.5, exactly the releases the site pins; the agentkit descriptor documents the kit's 1.7.x capabilities (Omarchy, `qwen`, the `*-local` kinds, `AGENTKIT_KIND_ALIASES`) and the devcontainer descriptor claims neither `qwen` nor `*-local`. The four releases it moved: herdr-peers `v2.4.3`, AI Diff Reviewer `v3.4.5`, coding-agents-kit `v1.7.1` (tag commit `a0dbf64`, release `SHA256SUMS` sha256 `62a1083f…`; a patch on 1.7.0, which adds Omarchy support, Qwen Code and kinds for a local model server; 1.7.1 raises the local kinds' default output limit to 8192 tokens; interface 1) and devcontainer-kit `v1.5.3` (tag commit `b43df04`, release `SHA256SUMS` sha256 `480e4c86…`, 44 entries; the image moves to coding-agents-kit 1.7.1 and herdr-peers 2.4.3, without exposing the new `qwen` or `*-local` kinds, and the repository dogfoods pack 8.1.7 and AI Diff Reviewer 3.4.5; interface 2). This repository's own dev container was not re-rendered or rebuilt in this change. The changed `dwp-next-action/v1` schema is republished byte-identical at `public/schema/dwp-next-action/v1.json`; every other published schema is unchanged. The homepage's instruction-byte table was re-measured on the `v8.1.7` export (`refine` 77,311 and `verify` 36,879 bytes; the other flows are unchanged), and the `v8.1.8` export measures the same bytes for every flow. The vendored `herdr-peers` copy moves to `v2.4.3` (tag commit `a24e201`; the autopilot's prose nudge no longer claims the developer's approval, protocol unchanged), installed with `npx --yes skills@1.11.0 add https://github.com/DailybotHQ/herdr-peers/tree/v2.4.3 --skill herdr-peers -y`; its 37 skill files match the release `SHA256SUMS` (digest `b083f0fcf04e232e71056e352f4db317df3e4f1f69218c5f63b47e5f717b6f2d`). The vendored AI Diff Reviewer (`v3.4.5`) and Dailybot (`v3.25.7`) copies were refreshed by the release automation (commit `4d028b05`), and their pins follow those vendored tags. The 10 reviewer files are byte-identical to the v3.4.5 release bundle, which matches its `SHA256SUMS` (digest `a3b50556f8d2f033e9ddd0cf4d15a7e57f0e9d65b2ded5c2299aefe477478222`).

**Previous vendored provenance (2026-12-07, DWP 8.0.0):** the `deepworkplan` copy moves to the stable upstream release **`v8.1.5`** (tag commit `ebda4d8`; 8.1.0 added host loops — the read-only `dwp-plan-status/v1` surface and the `dwp-next-action/v1` step — 8.1.1 closes the gaps an unattended loop could hit, 8.1.2 moves the Dailybot descriptor to v3.25.2, 8.1.3 makes next-action name unevaluated or stale invariants, and 8.1.4 counts each open delegation as its own owed closure item and moves every addon descriptor to the wave's final releases; 8.1.5 moves them to the follow-up patches), installed with `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.1.5 --skill deepworkplan --force -y`; all 194 files are byte-identical to the release `SHA256SUMS` (digest `f7c4795d905ebb4433352bf6245abfb234660b3e33f56efcb859b3435fdcd72b`) and no extra file is present. Its descriptors name herdr-peers 2.4.2, coding-agents-kit 1.6.2 (release `SHA256SUMS` sha256 `c0047854…`), devcontainer-kit 1.5.1 (tag commit `af71671`, release `SHA256SUMS` sha256 `6420408a…`), deepworkplan-vim 1.1.4 (release `SHA256SUMS` sha256 `8dda6762…`), Dailybot 3.25.6 and AI Diff Reviewer 3.4.4, the same releases the site pins apart from devcontainer-kit `v1.5.2` (tag commit `8499736`, release `SHA256SUMS` sha256 `1669a23c…`; coding-agents-kit 1.6.2, deepworkplan-vim 1.1.4 and the Dailybot CLI 3.31.4 in the image); 8.1.5 changes only those descriptors and the pack's own release vendoring. None changes an interface. The new schemas are published at `public/schema/dwp-plan-status/v1.json` and `public/schema/dwp-next-action/v1.json`, and `public/schema/plan-contract/v8.json` follows the release. The vendored `herdr-peers` copy moves to `v2.4.2` (installed with `npx --yes skills add DailybotHQ/herdr-peers@v2.4.2 --skill herdr-peers --force -y`); its 37 skill files match the release `SHA256SUMS` (digest `0e7962f55354134da545d9d180c321cb8b019c93956f404c6c96e423c6a3bab2`). The vendored AI Diff Reviewer (`v3.4.4`) and Dailybot (`v3.25.6`) copies were refreshed by the v5.0.94 and v5.0.96 release automation, and their pins follow those vendored tags. The 10 reviewer files are byte-identical to the v3.4.4 release bundle, which matches its `SHA256SUMS` (digest `80419fec35e23d8ca8be1a902aba1e5629ce2b0c3bb5d88210b1e3a58add80fe`).

**Previous vendored provenance (2026-11-19, DWP 8.0.0):** the `deepworkplan` copy moves to the stable upstream release **`v8.0.6`** (`latest`, tag commit `8b348b9`, from the merge of pack PR #111), installed with `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.0.6 --skill deepworkplan --force -y`; all 188 files are byte-identical to the release `SHA256SUMS` (digest `1f807e4c9241f445de6be9c2aea8b711e696c86862aa0201d5378707afe531ee`) and no extra file is present. 8.0.6 moves the devcontainer descriptor to devcontainer-kit `v1.4.4` (tag commit `c27e8df`, release `SHA256SUMS` sha256 `8926e576…`; the image moves to coding-agents-kit 1.5.1 and the Dailybot CLI 3.29.2), so its descriptors name herdr-peers 2.2.1, coding-agents-kit 1.5.1, devcontainer-kit 1.4.4 and deepworkplan-vim 1.1.0; the site pins the later patches herdr-peers `v2.2.2`, coding-agents-kit `v1.5.2` and deepworkplan-vim `v1.1.1`, which change no addon interface. The v8 schemas are unchanged and stay byte-identical at `public/schema/{plan-contract,journal-event,plan-snapshot}/v8.json`. The vendored `herdr-peers` copy moves to `v2.2.2` (tag commit `b59c569`, a maintenance release with protocol 2 and no behaviour change), installed with `npx --yes skills add DailybotHQ/herdr-peers@v2.2.2 --skill herdr-peers --force -y`; its 37 skill files match the release `SHA256SUMS` (digest `138e66c6c734bb1bd743946d5da36b0716f903603d9ae7c2fb315a943db578d3`). The vendored Dailybot skill moves to `v3.23.21` through the release installer.

**Pack v8.0.5 (2026-11-19):** the copy was **`v8.0.5`** (tag commit `edf0896`, from the merge of pack PR #110), installed with `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.0.5 --skill deepworkplan --force -y`; all 188 files are byte-identical to the release `SHA256SUMS` (digest `5d22f6c5468e8ac53e9f906815e9b1cd3aa01ed19e0ba041c93b5339cd3d402d`) and no extra file is present. 8.0.5 moves the agentkit descriptor to coding-agents-kit `v1.5.1` (tag commit `1f31c11`, release `SHA256SUMS` sha256 `fb4c71ed…`; npm-installed CLIs keep their native platform binary, and an install whose CLI cannot start fails), so the descriptors name exactly the releases the site pins (herdr-peers `v2.2.1`, coding-agents-kit `v1.5.1`, devcontainer-kit `v1.4.3`, deepworkplan-vim `v1.1.0`). The v8 schemas are unchanged and stay byte-identical at `public/schema/{plan-contract,journal-event,plan-snapshot}/v8.json`. The vendored `herdr-peers` copy stays at `v2.2.1`.

**Pack v8.0.4 (2026-11-18):** the copy was **`v8.0.4`** (tag commit `cb4c92c`, from the merge of pack PR #109), installed with `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.0.4 --skill deepworkplan --force -y`; all 188 files are byte-identical to the release `SHA256SUMS` (digest `b5b5a4f759734707dd98f76ff04e3b269be43895f28f0a27ba0f35341afe5338`) and no extra file is present. 8.0.4 moves the addon descriptors to devcontainer-kit `v1.4.3` (tag commit `8aa864a`, release `SHA256SUMS` sha256 `fb16da00…`; the image bakes Herdr 0.9.5 and herdr-peers 2.2.1) and herdr-peers `v2.2.1`, so the descriptors now name exactly the releases the site pins (herdr-peers `v2.2.1`, coding-agents-kit `v1.5.0`, devcontainer-kit `v1.4.3`, deepworkplan-vim `v1.1.0`). The v8 schemas are unchanged and stay byte-identical at `public/schema/{plan-contract,journal-event,plan-snapshot}/v8.json`. The vendored `herdr-peers` copy stays at `v2.2.1`.

**Pack v8.0.3 (2026-11-17):** the copy was **`v8.0.3`** (tag commit `1033558`, from the merge of pack PR #108), installed with `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.0.3 --skill deepworkplan --force -y`; all 188 files are byte-identical to the release `SHA256SUMS` (digest `f40ebde7c45654b316703bf7a2435dd645e39eebca4327529489ca82dcc2c1e3`) and no extra file is present. 8.0.3 makes `queue.py` refuse lifecycle transitions it does not name (`queued` to `done` stays allowed), makes the Herdr notifier require the `plan-event-v1` schema, adds the refine reorder caveat and moves the devcontainer descriptor to devcontainer-kit `v1.4.2` (tag commit `bb8165d`, release `SHA256SUMS` sha256 `c8f2b57d…`; Node 24.22.3 and herdr-peers' state kept on the state volume). The v8 schemas are unchanged and stay byte-identical at `public/schema/{plan-contract,journal-event,plan-snapshot}/v8.json`. The descriptors pin herdr-peers 2.2.0, coding-agents-kit `v1.5.0`, devcontainer-kit `v1.4.2` and deepworkplan-vim `v1.1.0`, the releases the site pins except herdr-peers: `herdr-peers` moves to **`v2.2.1`** (tag commit `6b9f17d`, protocol 2, no wire change; revive refuses to start without coding-agents-kit 1.3.0+), installed with `npx --yes skills add https://github.com/DailybotHQ/herdr-peers/tree/v2.2.1 --skill herdr-peers --force -y`, all 37 skill files verified against the release `SHA256SUMS` (50 entries, digest `9855c62532381915b7f562fcec5649787bc5345d59243ac692051662469f5d93`).

**Pack v8.0.2 (2026-11-16):** the copy was **`v8.0.2`** (tag commit `4d3e2f6`, 188 files verified against the release `SHA256SUMS`, digest `332e8f9a51fe818f5e78839f99f92b60fce2b6eed8383d5e90b91c994ca019f5`); 8.0.1 moved the vim pin to deepworkplan-vim `v1.1.0`, 8.0.2 adds the v8 docs and verify fixes and pins devcontainer-kit `v1.4.0` and herdr-peers `v2.2.0`; the v8 schemas are unchanged) over **`v8.0.0`** (`latest`, tag commit `ff96b9e`, the `[graduate]` merge of pack PR #104 from `v8.0.0-beta.1`), installed with `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v8.0.0 --skill deepworkplan --force -y`; all 188 files are byte-identical to the release `SHA256SUMS` (digest `cb877b165b94fb8a23561ffb6dcc71e7ab9e92ad44c2f2eeef2378cc62a91408`). The release implements DWP standard 8.0.0: new plans default to `plan-contract/v8`, v7, v6 and v5 plans keep their recorded generation, and v8 plans keep `plan-manifest/v7`. The three v8 schemas, frozen at the tag, are copied byte for byte to `public/schema/plan-contract/v8.json` (`cb543120…`), `public/schema/journal-event/v8.json` (`a9afd755…`) and `public/schema/plan-snapshot/v8.json` (`e2ef90ed…`). `herdr-peers` moves to **`v2.2.0`** (tag commit `fc19e77`, 37 files verified, digest `694766b8…`; 2.2.0 adds revive), the release the pack 8.0.2 Herdr descriptor pins; coding-agents-kit `v1.5.0` (`d8057636…`), devcontainer-kit `v1.4.0` (`67761d9e…`) and deepworkplan-vim `v1.1.0` (`b6942c21…`) are the documented addon pins.

**Pack v7.12.2 train (2026-11-16, herdr-peers 2.0.0 train):** the `deepworkplan` copy moves to the stable upstream release **`v7.12.2`** (`latest`, annotated tag peeling to commit `9569b69`; the patch lets the Herdr addon descriptor accept herdr-peers interface 1 or 2 and pins herdr-peers `v2.0.0`, ending the silent-abilities regression a protocol 2 install caused against 7.12.1's `interface: 1` descriptor; coding-agents-kit stays `v1.4.0`, devcontainer-kit `v1.1.2`, deepworkplan-vim `v1.0.1`, the AI Diff Reviewer `v3.3.16` and the Dailybot addon `v3.23.20`), installed with the same `@tag` form — `npx --yes skills add DailybotHQ/deepworkplan-skill@v7.12.2 --skill deepworkplan -y` — and byte-identical to the tag: all 182 files verified against the release `SHA256SUMS`, whose sha256 digest is `8c44afad…`, and the installed file set equals the manifest's; `skills-lock.json` records `ref: v7.12.2` with the tag commit. The vendored `herdr-peers` stays at **`v2.0.0`** (digest `97509f91…`, 37 files), now equal to the pack's Herdr descriptor. The addon registry `.dwp/config.json` records the in-pack addons at `v7.12.2`. The site's ecosystem pins are otherwise unchanged; this repository's container is not re-rendered in this change.

**Pack v7.12.1 train (2026-11-16, loop train, final head):** the `deepworkplan` copy moved to the stable upstream release **`v7.12.1`** (`latest`; 7.12.0 registered plans with the herdr-peers loop plus the Dailybot notifier and moved the addon descriptors to herdr-peers `v1.3.1` and coding-agents-kit `v1.3.0`; 7.12.1 — the notifier fix, accepting the `herdr-peers/plan-event-v1` event name with its stdin capped at 64 KiB and `plan_lead_moved` mapped — moves the coding-agents-kit descriptor to `v1.4.0`), installed with the same `@tag` form — `npx --yes skills add DailybotHQ/deepworkplan-skill@v7.12.1 --skill deepworkplan -y` — and byte-identical to the tag: all 182 files verified against the release `SHA256SUMS`, whose sha256 digest is `a8b737d9…`; `skills-lock.json` records `ref: v7.12.1`. The vendored `herdr-peers` moves to **`v2.0.0`** (annotated tag on commit `d2008d7`; release `SHA256SUMS` sha256 `97509f91…`; all 37 files verified; protocol 2 — lead appointment on the human's explicit word with `lead verify` before any merge/tag/release, the opt-in fail-closed autopilot brain needing coding-agents-kit 1.3.0+, and the plan queue), equal to the pack v7.12.1-era descriptor movement; the earlier 1.3.x state (36 files, digest `c90bce90…`) is superseded — the descriptor-ahead state of the earlier trains ended with 7.12.0. The site's ecosystem pins stand at coding-agents-kit `v1.4.0`, herdr-peers `v2.0.0` and deepworkplan-vim `v1.0.1`; devcontainer-kit moves to `v1.2.0` — its image now bakes herdr-peers 1.3.1, coding-agents-kit 1.4.0 and the vendored pack 7.12.1 (Vim 1.0.1 unchanged); the addon registry `.dwp/config.json` records the in-pack addons at `v7.12.1` and herdr at `v1.3.1`; this repository's container is not re-rendered in this change.

**herdr-peers v1.3.0 train (2026-11-15):** the `deepworkplan` copy is still the stable upstream release **`v7.10.2`** (tag commit `13c3b8d`, release `SHA256SUMS` sha256 `e011b7e8…`, all 180 files verified — the pack does not move in this train). The vendored `herdr-peers` moves to **`v1.3.0`** (annotated tag on commit `645d028`; release `SHA256SUMS` sha256 `135abb69…`; all 34 files verified) with `npx --yes skills add DailybotHQ/herdr-peers@v1.3.0 --skill herdr-peers -y`; the release adds the loop — `autopilot --loop` keeps every open plan running to its end on every machine — plus `--notify`/`--notify-env`, the read-only `plans` and `fleet` verbs, and the fleet UI (background mode and the starting-pane fix landed in 1.2.4), protocol 1 unchanged. The site's herdr-peers pin moves to `v1.3.0` with it, one release ahead of the 1.2.2 that the pack `v7.10.2` Herdr descriptor still records, until pack 7.12.0 pins the loop train; the devcontainer-kit image statement stays as the /kit pages carry it (the `v1.1.2` image bakes herdr-peers 1.2.1). The site's agentkit pin moves to coding-agents-kit `v1.3.0` the same evening (annotated tag on commit `b4d3ba4`; release `SHA256SUMS` sha256 `5d9b215f…`; pick-v2 — `ak pick --kinds` with per-kind model override and `--json` launch contracts — and `--model` as a head flag; interface 1 unchanged; `ak update` ships later as v1.4.0), also one release ahead of the pack `v7.10.2` agentkit descriptor (1.2.0) until pack 7.12.0. The addon registry `.dwp/config.json` records herdr `v1.3.0`; this repository's container is not re-rendered in this change.

**Pack v7.10.2 + herdr-peers v1.2.2 train (2026-11-15):** the `deepworkplan` copy is the stable upstream release **`v7.10.2`** (`latest`, tag commit `13c3b8d`; the CI-only train that also moves the addon pins — the Herdr addon to herdr-peers `v1.2.2`, agentkit to coding-agents-kit `v1.2.0` (tag commit `688fd05`; `ak last`, Herdr pane restore through `ak`; interface 1 unchanged) and devcontainer-kit to `v1.1.2`, with the AI Diff Reviewer at `v3.3.16` and the Dailybot addon at `v3.23.20`), installed with the same `@tag` form — `npx --yes skills add DailybotHQ/deepworkplan-skill@v7.10.2 --skill deepworkplan -y` — and byte-identical to the tag: all 180 files verified against the release `SHA256SUMS`, whose sha256 digest is `e011b7e8…`; `skills-lock.json` records `ref: v7.10.2`. The vendored `herdr-peers` moves to **`v1.2.2`** the same day (tag commit `992e433`; release `SHA256SUMS` sha256 `72cf2cf7…`; all 32 files verified; a fix-only patch whose autopilot answers a question shown with a preview beside its options and recognises the recommended mark in Spanish, French, German and Italian), equal to the pack's Herdr descriptor. The site's ecosystem pins stand at coding-agents-kit `v1.2.0`, herdr-peers `v1.2.2` and deepworkplan-vim `v1.0.1`; devcontainer-kit stays at `v1.1.2` — its image still bakes herdr-peers `v1.2.1`, coding-agents-kit `v1.1.0` and deepworkplan-vim `v1.0.1`, which the /kit pages state; the addon registry `.dwp/config.json` records the in-pack addons at `v7.10.2` and herdr at `v1.2.2`; this repository's container is not re-rendered in this change.

**Pack v7.10.1 train (2026-11-15):** the `deepworkplan` copy was the stable upstream release **`v7.10.1`** (`latest`, tag commit `ceb53b8`; 7.10.0 — tag commit `a41c855`, 2026-10-26 — settled each consequential decision through a herdr-peers `decide` debate when the Herdr addon is enabled, and 7.10.1 pinned the Herdr addon to herdr-peers `v1.2.1`, with the AI Diff Reviewer at `v3.3.16` and the Dailybot addon at `v3.23.20`), installed with the `@tag` form the skills CLI honours — `npx --yes skills add DailybotHQ/deepworkplan-skill@v7.10.1 --skill deepworkplan -y` — and byte-identical to the tag: all 180 files verified against the release `SHA256SUMS`, whose sha256 digest is `80be3b01…`; `skills-lock.json` recorded `ref: v7.10.1` (only the `deepworkplan` entry moved). The vendored `ai-diff-reviewer` **v3.3.16** and `dailybot` **v3.23.20** equaled the pack's own addon pins, as did the vendored `herdr-peers` **v1.2.1** against the pack's Herdr descriptor. The site's ecosystem pins stood at coding-agents-kit `v1.1.0`, herdr-peers `v1.2.1` and deepworkplan-vim `v1.0.1`; devcontainer-kit moved to `v1.1.2` (interface 2 unchanged; the patch re-baked herdr-peers `v1.2.1` in the image, with coding-agents-kit `v1.1.0` and deepworkplan-vim `v1.0.1` unchanged in it); the addon registry `.dwp/config.json` recorded the in-pack addons (dependency-upgrade, design-system) at `v7.10.1`; this repository's container was not re-rendered in that change.

**Pack v7.9.0 train (2026-10-25):** the `deepworkplan` copy was the stable upstream release **`v7.9.0`** (`latest`, tag commit `cf935e3`; it pinned herdr-peers `v1.1.0`, whose release adds native debates, and the AI Diff Reviewer at `v3.3.16`), installed by the same tree-URL flow — `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v7.9.0 --skill deepworkplan --force -y` — and byte-identical to the tag (178 files; the previous copy matched `v7.8.1` with no local adaptations); its release `SHA256SUMS` digest is `96aba583…`, and `skills-lock.json` recorded `ref: v7.9.0`. `ai-diff-reviewer` **v3.3.16** (equal to the pack's pin) and `dailybot` **v3.23.20** (ahead of the pack's `v3.23.17` pin then; the release ships no `SHA256SUMS`) were installed by tree URL. The site's ecosystem pins moved with it: coding-agents-kit `v1.1.0`, herdr-peers `v1.1.0` and deepworkplan-vim `v1.0.1`; devcontainer-kit moved to `v1.1.1` (interface 2 unchanged), whose image bakes herdr-peers `v1.1.0`, coding-agents-kit `v1.1.0` and deepworkplan-vim `v1.0.1`; this repository's container was not re-rendered in that change.

**herdr-peers (2026-11-15):** vendored at **`v1.2.1`** (tag commit `6c493ec`; release `SHA256SUMS` sha256 `aef2c64c…`) with `npx --yes skills add DailybotHQ/herdr-peers@v1.2.1 --skill herdr-peers -y`; all 32 skill files verified against the release `SHA256SUMS`, `herdr-peers --version` reports `1.2.1 (protocol 1)`, and `skills-lock.json` records `ref: v1.2.1` (the skills CLI 1.8.1 rewrote the lock file as version 2 and recomputed the other entries' hashes; no vendored file of the other skills changed). The site's herdr-peers pin moves to `v1.2.1` with it (autopilot, added in 1.2.0, and its 1.2.1 fix; protocol 1 unchanged), ahead of the `v1.1.0` that pack `v7.9.0` and the devcontainer-kit `v1.1.1` image carry. The addon registry records herdr `v1.2.1`; the container image (dck `v1.0.1`) still bakes `v1.0.0` until it is re-rendered. The skill was first vendored at `v1.1.0` on 2026-10-26 (30 files verified, never merged on its own).

**Previous vendored provenance (2026-10-13):** the `deepworkplan` copy was the stable upstream release **`v7.8.1`** (`latest`; a patch that pins coding-agents-kit `v1.0.1` — every ak profile, `@default` included, is an independent account, also inside dck containers — and devcontainer-kit `v1.0.1`), installed by the same tree-URL flow — `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v7.8.1 --skill deepworkplan --force -y`, run in the dev container — the installed `version:` asserted equal to the tag, the release `SHA256SUMS` checked against its published digest (`5b288fad…`), and all 178 files verified against it; `skills-lock.json` records `ref: v7.8.1`. The container is re-rendered with devcontainer-kit `v1.0.1` (`dck init --yes`, `dck.toml` unchanged; its login profile no longer points `CLAUDE_CONFIG_DIR`/`CODEX_HOME` at the default profile) and rebuilt; `ak usage` inside lists `claude @default` and `codex @default` apart from the named profiles. `ai-diff-reviewer` is at **v3.3.15** (release-workflow refresh, one patch ahead of the pack's pin). It supersedes `v7.8.0` (2026-10-13, tag commit `17d71ec`; the ecosystem 1.0 pins: coding-agents-kit, herdr-peers, devcontainer-kit and deepworkplan-vim each at `v1.0.0` with their `SHA256SUMS` digests, and the AI Diff Reviewer `v3.3.14` / Dailybot `v3.23.17` pins equal to the vendored copies), installed by the same tree-URL flow — `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v7.8.0 --skill deepworkplan --force -y`, run in the dev container — the installed `version:` asserted equal to the tag, the release `SHA256SUMS` checked against its published digest (`a43fc0f2…`), and all 178 files verified against it (the tree is exactly that file set); `skills-lock.json` records `ref: v7.8.0`; the command templates are unchanged, so the delegators need no refresh. `ai-diff-reviewer` **v3.3.14** (byte-identical to the skill tree in the release tarball, whose `SHA256SUMS` entry was checked; `SHA256SUMS` sha256 `57e185ba…`) and `dailybot` **v3.23.17** (the release ships no `SHA256SUMS`) were installed by tree URL with `--force -y`. The container is re-rendered with devcontainer-kit `v1.0.0` (`dck init --yes`, only dck-managed files; `dck.toml` and its `antigravity` kind unchanged; coding-agents-kit, herdr-peers and deepworkplan-vim `v1.0.0` in the image; not rebuilt in this change). It supersedes `v7.7.1` (2026-10-12, `c03ed3cb…`, tag commit `8fdf831`; swarm autonomy from `v7.7.0`: guide §17, `shared/swarm.py`, AGENT_PROTOCOL §7.5, the quality bar §5.1.4 and the `dwp-handoff/v1` schema, whose `from.pane` `v7.7.1` makes required; the addon pins for coding-agents-kit `v0.7.1`, devcontainer-kit `v0.3.7`, herdr-peers `v0.3.2` and deepworkplan-vim `v0.7.0`, and the AI Diff Reviewer `v3.3.12` / Dailybot `v3.23.15` pins equal to the vendored copies), installed with the tree-URL form the skills CLI honours — `npx --yes skills add https://github.com/DailybotHQ/deepworkplan-skill/tree/v7.7.1 --skill deepworkplan --force -y` (the `@tag` form is not honoured), run in the dev container — the installed `version:` asserted equal to the tag, the release `SHA256SUMS` checked against its published digest (`c03ed3cb…`), and all 178 files verified against it (the tree is exactly that file set); `skills-lock.json` records `ref: v7.7.1`; the command templates are unchanged, so the delegators need no refresh. That container was rendered with devcontainer-kit `v0.3.7` (`antigravity` added to `[agents] clis`; coding-agents-kit `v0.7.1` and herdr-peers `v0.3.2` in the image). `v7.7.1` superseded `v7.7.0` (2026-10-12, `db4a6690…`, tag commit `61de123`, 178 files, never published here), `v7.6.3` (2026-10-12, `ddb48654…`, tag commit `782e1e7`, 175 files), `v7.6.2` (2026-10-12, `1972d6b6…`, tag commit `51c0c66`) and `v7.6.1` (2026-10-12, `c112bb72…`, tag commit `cc0f073`), installed by the same flow, which superseded `v7.6.0` (2026-10-11, `99f0dbf3…`). The `v7.6.1` upgrade ran the pack's all-addons planner (`shared/addon_sync.py plan`, `onboard/all-addons.md`): the repository-level rows (ai-diff-reviewer, dailybot, the in-pack dependency-upgrade and design-system) and the agentkit record were `current`; the container was re-rendered with devcontainer-kit `v0.3.0` (`dck init`, idempotent; the start hook `docker/local/dev-setup-hook.sh` kept) and rebuilt from scratch (container and its nine named volumes removed, no-cache build), then re-rendered with `v0.3.1` (herdr-peers `v0.2.2` inside) and rebuilt again. For `v7.6.2` the container was re-rendered with `v0.3.2` (coding-agents-kit `v0.5.1` and its three skills in the image; `dck rebuild` re-registers Herdr and the mesh), and for `v7.6.3` with `v0.3.5` (`dck init --yes`, only dck-managed blocks; coding-agents-kit `v0.5.3` and herdr-peers `v0.2.3` in the image, `HERDR_PEERS_SELF` exported in login shells). With devcontainer-kit `v0.3.5`, coding-agents-kit `v0.5.3` and herdr-peers `v0.2.3` also on the host, the registry records devcontainer `v0.3.5`, agentkit `v0.5.3`, herdr `v0.2.3`, vim `v0.7.0` and the in-pack addons at `v7.6.3`. The planner reads each side where it lives: on the host, herdr and vim (container-level) stay pending; inside the container, devcontainer (a host kit) does. The addon registry `.dwp/config.json` is tracked (the only tracked file under `.dwp/`). `ai-diff-reviewer` was vendored at **v3.3.9** (identical to the skill tree in the release tarball, whose `SHA256SUMS` entry was checked) and `dailybot` at **v3.23.12** (tag commit `cf671f8`; the release ships no `SHA256SUMS`), both by tree URL with `--force -y` on 2026-10-11; release workflows then refreshed them to **v3.3.11** and **v3.23.14** (installed `version:` asserted equal to the tag, `skills-lock.json` recording the hash). Pack `v7.6.3` pins those versions, so the public pins match the vendored copies (reviewer release `SHA256SUMS` sha256 `d384c1ff…`; pack baseline `dailybot-cli >= 3.9.0`, the Plan sub-skill needs `>= 3.25.0`). Local adaptation remains the command delegators, refreshed from the skill's own `onboard/command-templates/` (unchanged in this release).

> Full mechanics — the refresh sequence step by step, failure semantics, the official CLI publishing step and its namespace strategy, and the provenance history including this repository's own upstream contribution — live in [Addon refresh — the full sequence](#addon-refresh--the-full-sequence).

## Architecture Patterns

### 1. Astro Components

`.astro` files are the foundation. Script block (frontmatter) runs at build time. Use for all non-interactive content. Svelte is only for interactive components.

```astro
---
interface Props {
  title: string;
  count?: number;
}
const { title, count = 5 } = Astro.props;
---

<section class="py-12">
  <h2 class="text-2xl font-bold text-gray-900 dark:text-gray-100">{title}</h2>
</section>
```

### 2. Content Collections

Methodology, spec, kit, and pages content use Astro Content Collections with Zod schemas defined in `src/content.config.ts`.

### 3. Svelte Integration

Use Svelte for interactive components. Always include a `client:*` directive (`client:visible` preferred over `client:load`).

### 4. Page Wrapper Pattern (MANDATORY)

Pages in `src/pages/` are ultra-minimal routing wrappers. All logic lives in `*Page.astro` components in `src/components/pages/`. Adding a new page is exactly **two** wrappers regardless of how many languages ship: one default-language file at the root and one dynamic `[lang]` file that covers all 16 (or N) non-default languages.

**Key rules:**

- Page components handle `MainLayout` internally — wrappers **never** import `MainLayout`
- The default-language wrapper passes `lang="en"` as a string literal; the dynamic wrapper derives `lang` from `Astro.params`
- For a new page: create **1 `*Page.astro` component** + **1 default-lang wrapper** + **1 `[lang]` dynamic wrapper** (regardless of how many languages exist)
- All user-visible text uses `getTranslations(lang)`, all URLs use `getUrlPrefix(lang)`
- Add the new page's slug to `KNOWN_BASE_PATHS` in `src/middleware.ts` — one entry covers every language

**Page component** (`src/components/pages/AboutPage.astro`):

```astro
---
import MainLayout from '@/layouts/MainLayout.astro';
import { getTranslations } from '@/lib/translations';
import { getUrlPrefix, type Language } from '@/lib/i18n';

interface Props { lang: Language; }
const { lang } = Astro.props;
const t = getTranslations(lang);
const prefix = getUrlPrefix(lang);
---

<MainLayout lang={lang} title={t.aboutPage.title} description={t.aboutPage.description}>
  <!-- page content using t.* for text, prefix for URLs -->
</MainLayout>
```

**Default-lang wrapper** (`src/pages/about.astro` — 3 lines):

```astro
---
import AboutPage from '@/components/pages/AboutPage.astro';
---
<AboutPage lang="en" />
```

**Dynamic `[lang]` wrapper** (`src/pages/[lang]/about.astro` — covers all non-default languages):

```astro
---
import AboutPage from '@/components/pages/AboutPage.astro';
import { getActiveNonDefaultLanguages, type Language } from '@/lib/i18n';

export function getStaticPaths() {
  return getActiveNonDefaultLanguages().map((lang) => ({ params: { lang } }));
}

const { lang } = Astro.params as { lang: Language };
---
<AboutPage lang={lang} />
```

### 5. i18n Routing

The default language (English) is served from `src/pages/` at the root. Every non-default active language is served from the single dynamic `src/pages/[lang]/**` tree — `getStaticPaths()` enumerates the registry via `getActiveNonDefaultLanguages()`, so adding a new language requires zero edits in `src/pages/`. Page components in `src/components/pages/` receive `lang` and handle translations internally.

### 6. Internal Hub (Dev-Only)

Dev-only portal at `/internal/`. Uses `InternalLayout` or `ShowcaseLayout` (never `MainLayout`). English-only, no Page Wrapper pattern. Automatically excluded from production builds via three layers (post-build deletion, sitemap filter, noindex meta).

### Addon refresh — the full sequence

**How addon refresh works.** [`release_and_publish.yml`](../.github/workflows/release_and_publish.yml) (which fires on every merge to `main`) has a dogfood step (Step 1a) that runs **before** the version bump and refreshes **only** `dailybot` and `ai-diff-reviewer`:

1. Resolves the latest tag of each auto-refreshed upstream skill via `gh release view --repo <owner/repo>`.
2. Compares against the vendored `SKILL.md` `version:` field. Only installs skills that actually moved.
3. Runs `npx --yes skills@1.11.0 add https://github.com/<repo>/tree/<tag> --skill <name> -y` — the exact command any downstream consumer would run, so this doubles as a live smoke test. Both `--yes` (npm's proceed prompt) AND `-y` (the skills CLI's agent-picker prompt) are required in a non-TTY runner — dropping either hangs the workflow indefinitely. The CLI is pinned because skills 1.11.0 removed `--force` from `add` (an existing install is overwritten by default); the tree-URL source pins the tag on every CLI version.
4. Asserts the invariant: installed `SKILL.md` version equals the requested tag. Refuses to proceed with the release if not.
5. If any files changed, commits `chore: dogfood vendored skills to (…)` locally with a selective subject that names ONLY the skills that moved (e.g., `chore: dogfood vendored skills to dailybot v3.23.2, ai-diff-reviewer v3.2.2`). Step 3's `git push --follow-tags` sends this commit alongside the version-bump commit and the tag in a single atomic push, and the dogfood commit appears in the auto-generated GitHub Release notes.

**Semantics.** Addon skill refresh is **release-driven**, not autonomous — no scheduled/cron refresh runs in the background. The auto-refreshed vendored copies advance only when a maintainer merges a PR to `main`, which is the same moment `release_and_publish.yml` cuts a new website release.

**Failure semantics.**
- `npx skills add` failure OR version-invariant mismatch → **fails the release** (a broken upstream tag must never quietly ship inside a website version).
- Transient `gh release view` blip (rate limit, temporary outage) → skips only that skill for this release; the release itself proceeds.
- Both auto-refreshed addon skills already at latest → clean no-op, no dogfood commit, release proceeds normally.

**Editing policy.**
- **Do not** hand-edit `.agents/skills/dailybot/` or `.agents/skills/ai-diff-reviewer/` — the next release will overwrite those edits. Contribute upstream, then merge any PR to trigger a website release that picks up the new upstream tag.
- **Do** treat `.agents/skills/deepworkplan/` as repo-adapted: changes there must be intentional and reviewed. Prefer contributing reusable improvements upstream in `DailybotHQ/deepworkplan-skill`, then re-adapting this copy deliberately — never rely on the release dogfood step to pull it in.

  **Vendored provenance recorded on 2026-09-17:** this copy was the released upstream tag **`v5.5.1`** (`3117819`), superseding `v5.5.0`, installed via the documented command `npx --yes skills add DailybotHQ/deepworkplan-skill@v5.5.1 --skill deepworkplan --force -y`. The recorded `diff -rq` was **byte-identical** against the tag's canonical `skills/deepworkplan/` tree — empty output — with `skills-lock.json` updated by the CLI itself (hash `f38b4f5c…`, superseding `019aecad…`).

**Historical website dogfood snapshot (2026-10-25):** `.agents/skills/deepworkplan/SKILL.md` declares
version **7.9.0** (stable, `latest`), installed by its pinned tag (tree-URL
form) and byte-identical to that tag (178 files) on 2026-10-25; it supersedes
`7.8.1` (2026-10-13, verified against the release `SHA256SUMS`, 178 files), `7.8.0` (2026-10-13), `7.7.1` (2026-10-12), `7.7.0` (2026-10-12, 178 files), `7.6.3` (2026-10-12, 175 files), `7.6.2` (2026-10-12, 175 files), `7.6.1` (2026-10-12, 175 files), `7.6.0` (2026-10-11, 175 files) and `7.5.1` (2026-10-10, 171 files), which superseded `7.1.0`. The implemented DWP standard is
**7.0.0**; new plans use the v7 contract by default, and existing plans keep
their recorded generation. The addon registry `.dwp/config.json` is tracked
(`.gitignore`: `.dwp/*` + `!.dwp/config.json`). Existing plans keep their recorded
generation and are never migrated implicitly.

**`v5.4.0` is the release that absorbed this repository's own contribution.** Between 2026-09-13 and 2026-09-17 this copy deliberately ran **ahead of** upstream, carrying a reviewed re-adaptation that pinned the AI Diff Reviewer addon to v2.3.0, named the **incomplete review** as a state distinct from a clean pass, added the normative rule that a plan's temporary and analysis output belongs in that plan's own `analysis_results/`, and resolved a `tmp/`-versus-plan-output contradiction between two spec surfaces. That work was contributed upstream as `DailybotHQ/deepworkplan-skill` PR #45, merged 2026-09-17, and released as `v5.4.0` one minute later. **Installing the tag therefore closed the divergence rather than destroying it** — the only delta between the previous re-adapted tree and `v5.4.0` was the `version:` stamp in fifteen `SKILL.md` files, which is the strongest available evidence that the re-adaptation matched what shipped. Standard remains aligned to **5.0.0** (no schema-line change; `v5.4.0` is a documentation and addon-contract release).

**Previous v6.0.2 copy (2026-10-01 → 2026-10-09):** the vendored tree was byte-identical to the released upstream tag at commit `dd1e10e` (verified with `diff -rq` against `git archive` of the tag on 2026-10-01); `skills-lock.json` records hash `3a421e59ddcdd5593ce2f7cd1c7d6b836c9b8fb225fab2ee67ea7fc842d2d162`. v6.0.2 only repins the Dailybot addon docs to agent-skill v3.23.2, so this supersedes the historical v5.5.1, v6.0.0 and v6.0.1 provenance above. The plain released tag install overwrites nothing that is not already upstream. If a divergence is ever reintroduced — the repo-adapted path this section authorizes — re-stamp this paragraph to say what it carries and that a tag install will overwrite it, exactly as the 2026-09-13 entry did. Local adaptation remains the command kit (nine delegators: seven `dwp-*` plus `/skill-create` and `/agent-create`, refreshed from the skill's own `onboard/command-templates/` on 2026-09-17) and this provenance protocol. This repository keeps the AI Diff Reviewer local review as the baseline and, since 2026-09-25, also runs a CI self-review (`.github/workflows/self-review.yml`): a single grok leg label-gated on `ready` (remove and re-add the label to re-run). The two addon skills (dailybot, ai-diff-reviewer) remain release-auto-refreshed — `ai-diff-reviewer` was refreshed to **v2.3.1** on 2026-09-17 and to **v3.1.1** on 2026-09-25 (PR #87 dogfood; installed `version:` asserted against the tag).

**Historical Dailybot addon snapshot (2026-10-09):** `.agents/skills/dailybot/SKILL.md` declares version **3.23.3** (and `ai-diff-reviewer` **3.3.0**), refreshed by the release workflow's dogfood step for `v5.0.29` (previously `v3.23.2`, installed with `npx --yes skills add DailybotHQ/agent-skill@v3.23.2 --skill dailybot --force -y` on 2026-10-01); `skills-lock.json` records the content hash. The pack exposes 17 capabilities (the former Tasks sub-skill is now **Plan**, under `dailybot plan`), requires `dailybot-cli >= 3.9.0` as its baseline and `>= 3.25.0` for Plan. The vendored `deepworkplan` v6.0.2 addon text pins the same 3.23.2, so the two vendored copies and the website's public pages agree.

### Official CLI publishing (same release workflow)

`release_and_publish.yml` **Step 6** publishes the official CLI — the
unscoped npm package **`deepworkplan`** — together with every website
release. The package is owned by whichever npm account the `NPM_TOKEN`
Automation token belongs to: generate it from the company account that
maintains the org's other packages (e.g. `universal-emoji-parser`) and
`deepworkplan` is listed alongside them. The CLI keeps its **own version
line** (independent of the website version): Step 6 publishes only when
the exact `cli/package.json` version is not already on the registry —
re-running a release is idempotent. To ship a new CLI version, bump
`version` in `cli/package.json` in any PR to `main`. When the secret is
absent, Step 6 skips with a loud warning and the website release proceeds
unaffected. The token lives only in GitHub Actions secrets — never in the
tree, never in chat.

**Namespace strategy (deliberate — do not "fix"):** the bare unscoped name
`deepworkplan` belongs to the *website client*, matching the domain exactly;
never rename this package to `@deepworkplan/cli`. The `@deepworkplan` npm
org (reserved 2026-09-13) is the home for future *methodology* packages —
a methodology installer either grows this same CLI (`deepworkplan init`
gaining a real installer) or ships under that scope. npm org names and
unscoped package names are separate namespaces, so both coexist.

## Build & Deployment

### Build Process

```bash
# Development
pnpm run dev              # Start dev server

# Production build
pnpm run build            # Build with type checking
pnpm run astro:preview    # Preview production build

# Cloudflare Pages
pnpm run build            # Build to dist/ folder (prebuild runs images:webp)
```

### Output Structure

```
dist/                    # Build output (Cloudflare Pages)
├── index.html
├── about/index.html
├── methodology/
│   ├── index.html
│   └── [docs]/
├── _astro/              # Bundled assets
│   ├── *.css
│   └── *.js
└── images/
```

### Cloudflare Pages Configuration

- Output directory: `dist/`
- Build command: `pnpm run build`
- Custom domain configured in Cloudflare dashboard

## Performance Considerations

1. **Static Generation**: All pages pre-rendered at build time
2. **Partial Hydration**: Only interactive components load JS
3. **Image Optimization**: Use Astro's `<Image>` component
4. **CSS Purging**: Tailwind removes unused styles
5. **Code Splitting**: JavaScript split per-island

## Future Considerations

- **Testing**: Vitest for units, Playwright for E2E
- **CMS Integration**: Potential headless CMS for content
- **More Languages**: Additional i18n support
