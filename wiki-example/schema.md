---
title: Schema
type: overview
created: 2026-04-09
updated: 2026-04-09
---

# Wiki Schema

This file defines the conventions for this wiki. It is co-evolved by the
human and the LLM as the wiki grows.

## Page Types

| Type | Directory | Purpose |
|------|-----------|---------|
| source | pages/sources/ | Summary of one ingested source document |
| entity | pages/entities/ | Page about a specific thing (person, org, tool, place) |
| concept | pages/concepts/ | Page about an idea, theory, pattern, or theme |
| synthesis | pages/syntheses/ | Cross-cutting analysis, comparison, or filed query answer |
| overview | (root) | Top-level synthesis of the entire wiki |

## Frontmatter

Every page requires YAML frontmatter:

```yaml
---
title: Human-Readable Title
type: entity | concept | source | synthesis | overview
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources: []
tags: []
---
```

## Linking

- Use `[[page-name]]` wikilinks (no path, no extension)
- Every page should have at least one inbound and one outbound link
- Cross-reference liberally — links are cheap, orphans are expensive
