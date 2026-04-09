# Schema Reference

Detailed conventions for wiki page structure, linking, and metadata.

## Page Type Details

### Source Pages (`pages/sources/`)

One page per ingested source. The definitive summary.

**Filename**: `YYYY-MM-DD-slugified-title.md` (date is source publication date,
or ingest date if unknown).

**Required sections**:
- **Summary**: 2–5 paragraph distillation of the source's key content
- **Key Claims**: bulleted list of the source's main assertions
- **Entities Mentioned**: wikilinks to entity pages created/updated
- **Concepts Discussed**: wikilinks to concept pages created/updated
- **Connections**: how this source relates to what's already in the wiki
- **Raw Notes**: optional, for quotes or details worth preserving verbatim

### Entity Pages (`pages/entities/`)

One page per distinct thing — a person, organization, tool, place, project,
dataset, etc.

**Filename**: `slugified-name.md`

**Required sections**:
- **Overview**: what this entity is, in 1–3 paragraphs
- **Key Facts**: structured facts (can use a table or bulleted list)
- **Appears In**: wikilinks to source pages where this entity is discussed
- **Related**: wikilinks to other entities and concepts

Entity pages grow over time. Each new source that mentions the entity adds to
it. When updating, integrate new information into existing sections rather
than appending a disconnected block.

### Concept Pages (`pages/concepts/`)

One page per idea, theory, pattern, framework, or theme.

**Filename**: `slugified-concept.md`

**Required sections**:
- **Definition**: what this concept is, clearly stated
- **Discussion**: elaboration, nuance, context
- **Sources**: wikilinks to source pages that discuss this concept
- **Related Concepts**: wikilinks to other concept pages
- **Open Questions**: things not yet resolved about this concept

### Synthesis Pages (`pages/syntheses/`)

Cross-cutting analysis. Created from queries, comparisons, or lint passes.

**Filename**: `YYYY-MM-DD-slugified-topic.md`

**Format is flexible** — tables, timelines, pro/con lists, narrative essays.
The key requirement: cite the wiki pages that informed the synthesis using
wikilinks.

## Frontmatter Fields

### Required (all pages)

| Field | Type | Description |
|-------|------|-------------|
| `title` | string | Human-readable title |
| `type` | enum | `source`, `entity`, `concept`, `synthesis`, `overview` |
| `created` | date | YYYY-MM-DD when page was created |
| `updated` | date | YYYY-MM-DD when page was last modified |

### Optional (all pages)

| Field | Type | Description |
|-------|------|-------------|
| `sources` | list | Source filenames that informed this page |
| `tags` | list | Freeform tags for categorization |
| `aliases` | list | Alternative names for this page (helps linking) |
| `status` | enum | `stub`, `draft`, `mature`, `stale` |

### Source-specific

| Field | Type | Description |
|-------|------|-------------|
| `source_type` | enum | `article`, `paper`, `book`, `chapter`, `transcript`, `note`, `data`, `other` |
| `source_author` | string | Author or creator |
| `source_date` | date | Publication/creation date |
| `source_url` | string | Original URL if applicable |

## Linking Rules

1. **Wikilinks only**: use `[[page-name]]` — no relative paths, no `.md` extension
2. **Bidirectional by convention**: if A links to B, B should link back to A
3. **Link on first mention**: in a given page, link a term the first time it appears
4. **Aliases**: if a page has `aliases: [ML, machine-learning]` in frontmatter,
   `[[ML]]` and `[[machine-learning]]` both resolve to it
5. **Red links are OK**: linking to a page that doesn't exist yet is fine —
   it signals a gap. The lint operation will surface these.

## Callout Reference

```markdown
> [!cite] source-filename
> Direct quote or paraphrased claim from the source.

> [!note]
> Editorial observation or ambiguity.

> [!warning]
> This information may be outdated or uncertain.

> [!contradiction]
> Source A claims X, but Source B claims Y. See [[relevant-page]].

> [!deprecated]
> Superseded by newer information from [[newer-source]].

> [!gap]
> This area needs more sources or investigation.
```

## Naming Conventions

| Item | Convention | Example |
|------|-----------|---------|
| Source page | `YYYY-MM-DD-slug.md` | `2024-03-15-attention-is-all-you-need.md` |
| Entity page | `slug.md` | `openai.md`, `geoffrey-hinton.md` |
| Concept page | `slug.md` | `reinforcement-learning.md` |
| Synthesis page | `YYYY-MM-DD-slug.md` | `2024-04-01-rl-vs-supervised-comparison.md` |
| Tags | lowercase, hyphens | `machine-learning`, `cognitive-science` |
