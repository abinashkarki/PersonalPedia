#!/usr/bin/env bash
set -euo pipefail

WIKI_ROOT="${1:?Usage: bootstrap.sh /path/to/wiki-root}"
TODAY="$(date +%Y-%m-%d)"

if [ -f "$WIKI_ROOT/schema.md" ]; then
  echo "Wiki already exists at $WIKI_ROOT — aborting."
  exit 1
fi

mkdir -p "$WIKI_ROOT"/{pages/{entities,concepts,sources,syntheses},raw/assets,artifacts}

cat > "$WIKI_ROOT/schema.md" << EOF
---
title: Schema
type: overview
created: $TODAY
updated: $TODAY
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

## Filename Convention

Lowercase, hyphens, no spaces. Examples:
- \`reinforcement-learning.md\`
- \`openai.md\`
- \`2024-01-15-attention-is-all-you-need.md\` (source, date-prefixed)

## Frontmatter

Every page requires YAML frontmatter:

\`\`\`yaml
---
title: Human-Readable Title
type: entity | concept | source | synthesis | overview
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources: []
tags: []
---
\`\`\`

Source pages add:
\`\`\`yaml
source_type: article | paper | book | transcript | note | other
source_author: Author Name
source_date: YYYY-MM-DD
source_url: https://...
\`\`\`

## Linking

- Use \`[[page-name]]\` wikilinks (no path, no extension)
- Every page should have at least one inbound and one outbound link
- Cross-reference liberally — links are cheap, orphans are expensive

## Citations

Reference sources inline with callout blocks:
\`\`\`markdown
> [!cite] source-filename
> Specific claim or quote from the source.
\`\`\`

## Callouts

| Callout | Purpose |
|---------|---------|
| \`> [!note]\` | Ambiguity, editorial comment |
| \`> [!warning]\` | Something may be outdated or uncertain |
| \`> [!contradiction]\` | Conflict between sources |
| \`> [!deprecated]\` | Content superseded by newer information |
| \`> [!gap]\` | Known missing information worth investigating |

## Evolution

This schema evolves. When new patterns emerge (e.g. a new page type, a new
frontmatter field, a new callout type), update this file. Log schema changes
in log.md.
EOF

cat > "$WIKI_ROOT/index.md" << EOF
---
title: Index
type: overview
created: $TODAY
updated: $TODAY
---

# Index

Catalog of all wiki pages. Updated on every ingest.

## Sources

_No sources ingested yet._

## Entities

_No entity pages yet._

## Concepts

_No concept pages yet._

## Syntheses

_No synthesis pages yet._
EOF

cat > "$WIKI_ROOT/log.md" << EOF
---
title: Log
type: overview
created: $TODAY
updated: $TODAY
---

# Log

Chronological record of wiki operations. Newest first.

---

## [$TODAY] bootstrap | Wiki initialized
Empty wiki created. Schema, index, log, and overview established.
Pages touched: schema.md, index.md, log.md, overview.md
EOF

cat > "$WIKI_ROOT/overview.md" << EOF
---
title: Overview
type: overview
created: $TODAY
updated: $TODAY
---

# Overview

_This wiki is empty. As sources are ingested, this page will evolve into a
top-level synthesis of all accumulated knowledge — the big picture, the key
themes, the central questions._
EOF

echo "Wiki bootstrapped at $WIKI_ROOT"
echo ""
echo "Structure:"
find "$WIKI_ROOT" -type f | sort | sed "s|$WIKI_ROOT/||"
