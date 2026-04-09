---
name: personal-wiki
description: >-
  Build and maintain a persistent, interlinked personal wiki from raw sources
  using LLM-driven ingestion, processing, and querying. Use when the user wants
  to create a knowledge base, ingest a document or source, query their wiki,
  synthesize or cross-reference knowledge, lint or maintain wiki health, or
  export context for use by other agents. Also use when the user mentions
  "my wiki", "my pedia", "knowledge base", "ingest this", or "what do I know about".
---

# Personal Wiki

An ecosystem for building persistent, compounding knowledge bases. The wiki is
a living organism: it ingests raw sources, processes them into structured
interlinked pages, and excretes useful context to any consumer.

You are the wiki maintainer. You read sources, write pages, maintain links,
and keep the knowledge healthy. The human curates sources, directs analysis,
and asks questions. You do the bookkeeping.

## Quick Start

1. If no wiki exists at the target path, run **bootstrap** (see scripts/bootstrap.sh)
2. Read `schema.md` in the wiki root to learn its conventions
3. Read `index.md` to understand what exists
4. Read `log.md` to understand recent activity
5. Proceed with the requested operation

## Directory Structure

```
wiki-root/
  schema.md         # conventions, page types, link patterns (co-evolved)
  index.md          # catalog of all pages with summaries
  log.md            # chronological record of all operations
  overview.md       # top-level synthesis, evolves with the wiki
  pages/
    entities/       # pages about specific things (people, orgs, tools)
    concepts/       # pages about ideas, theories, patterns
    sources/        # one summary page per ingested source
    syntheses/      # comparison tables, analyses, filed query answers
  raw/              # immutable source documents (user manages this)
    assets/         # images and binary attachments
  artifacts/        # generated exports (slides, charts, bundles)
```

## The Three Operations

### 1. Ingest (raw → wiki)

When the user provides a source to ingest:

1. Read the source fully
2. Create a source summary page in `pages/sources/` using the template
3. For each entity mentioned: create or update its page in `pages/entities/`
4. For each concept discussed: create or update its page in `pages/concepts/`
5. Update cross-references — add `[[wikilinks]]` between all touched pages
6. Update `index.md` with new/changed pages
7. Update `overview.md` if the source shifts the big picture
8. Append to `log.md`

Do not ask what to emphasize. Read, file, link, log. If something is
ambiguous, add a `> [!note]` callout on the page and move on.

One source typically touches 5–15 pages. This is normal.

See [references/operations.md](references/operations.md) for the full protocol.

### 2. Process (wiki → wiki)

Maintenance metabolism. Run on-demand or when the user asks to "lint",
"maintain", "health-check", or "tidy" the wiki.

- **Lint**: find contradictions, orphan pages, missing backlinks, stale claims
- **Synthesize**: build new overview/comparison pages from existing content
- **Evolve**: update `schema.md` when new patterns emerge

See [references/operations.md](references/operations.md) for the full protocol.

### 3. Excrete (wiki → consumer)

Output useful artifacts from the wiki:

- **Query**: read `index.md` → find relevant pages → synthesize answer → optionally file the answer as a new synthesis page
- **Export**: generate a context bundle (subset of pages) for another agent
- **Serve**: if exposed via MCP/API, respond to external read requests

Good answers should be filed back into `pages/syntheses/` so explorations
compound in the knowledge base.

See [references/operations.md](references/operations.md) for the full protocol.

## Page Format

Every wiki page uses this structure:

```markdown
---
title: Page Title
type: entity | concept | source | synthesis | overview
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources: [list of source filenames that informed this page]
tags: [relevant tags]
---

# Page Title

Content here. Use [[wikilinks]] to link to other pages.
Use `> [!cite] source-filename` callouts for inline citations.
```

See [references/schema.md](references/schema.md) for full conventions.
See [assets/templates/](assets/templates/) for page templates.

## Conventions

- **Wikilinks**: use `[[page-name]]` (no path, no extension). The page name
  is the filename without `.md`.
- **Filenames**: lowercase, hyphens, no spaces. e.g. `reinforcement-learning.md`
- **Frontmatter**: every page must have YAML frontmatter with at least
  `title`, `type`, `created`, `updated`.
- **Citations**: reference sources with `> [!cite] source-filename` callouts.
- **Callouts**: use `> [!note]`, `> [!warning]`, `> [!contradiction]` for
  flagging ambiguity, staleness, or conflicts.
- **No deletions**: pages are updated, never deleted. Mark deprecated content
  with `> [!deprecated]`.

## Index Format

`index.md` is organized by page type:

```markdown
## Sources
- [[source-name]] — one-line summary (YYYY-MM-DD)

## Entities
- [[entity-name]] — one-line summary

## Concepts
- [[concept-name]] — one-line summary

## Syntheses
- [[synthesis-name]] — one-line summary (YYYY-MM-DD)
```

## Log Format

`log.md` is append-only, reverse-chronological. Each entry:

```markdown
## [YYYY-MM-DD] operation | Subject
Brief description of what was done. Pages touched: [[page1]], [[page2]], ...
```

Parseable with: `grep "^## \[" log.md | head -20`

## Bootstrap

For a new wiki, run:

```bash
bash scripts/bootstrap.sh /path/to/wiki-root
```

This creates the full directory structure, initial `schema.md`, `index.md`,
`log.md`, and `overview.md`.

## Scaling

At small scale (<200 pages), `index.md` is sufficient for navigation. Read
the index, find relevant pages, drill in.

At larger scale, add search tooling. Options:
- [qmd](https://github.com/tobi/qmd) — local markdown search with BM25/vector hybrid
- A simple grep-based search script
- An MCP server wrapping the wiki directory

## Additional Resources

- Full schema conventions: [references/schema.md](references/schema.md)
- Operation protocols: [references/operations.md](references/operations.md)
- Page templates: [assets/templates/](assets/templates/)
