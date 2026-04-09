# PersonalPedia

A structured, AI-operated personal knowledge base. Built on plain markdown, powered by an MCP server, and designed to be queried, grown, and maintained by AI agents.

## What It Is

PersonalPedia is a personal wiki system where AI agents do the heavy lifting — ingesting sources, extracting entities and concepts, cross-referencing with wikilinks, and synthesizing answers from accumulated knowledge. You direct; the AI operates.

It's not a note-taking app with AI bolted on. The entire system is designed around how AI agents work: structured page types, explicit schemas, MCP tools for every operation, and a skill file that teaches any compatible agent how to use the wiki.

## How It Works

### The Taxonomy

Every page in the wiki is one of four types:

| Type | Purpose | Example |
|------|---------|---------|
| **Source** | Summary of one ingested document, article, or repo | "Attention Is All You Need" paper summary |
| **Entity** | A specific thing — person, tool, org, project | FastAPI, OpenAI, a specific researcher |
| **Concept** | An idea, pattern, or theme | Local-first architecture, prompt engineering |
| **Synthesis** | Cross-cutting analysis connecting multiple pages | Comparison of architectural approaches |

Pages are interlinked with `[[wikilinks]]` and tagged with YAML frontmatter. The wiki grows as a graph, not a list.

### The MCP Server

The heart of the system is `server/server.py` — a [FastMCP](https://github.com/jlowin/fastmcp) server that exposes the wiki as tools any MCP-compatible AI agent can use:

| Tool | What it does |
|------|-------------|
| `wiki_index` | List all pages with names and types |
| `wiki_read` | Read any page by name |
| `wiki_write` | Create or update a page |
| `wiki_search` | Keyword search with relevance scoring and snippets |
| `wiki_query` | Answer a question by searching and assembling relevant pages |
| `wiki_log` | Append operations to the changelog |
| `wiki_stats` | Page counts, total size, recent activity |

This means any agent connected via MCP — Claude, Cursor, or custom agents — can read, write, search, and query the wiki without file-system access or custom integrations.

### The Agent Skill

`SKILL.md` is an agent skill file that teaches AI assistants how to operate the wiki. It defines:

- **Ingest protocol** — how to process a new source into structured pages
- **Query protocol** — how to find and synthesize answers from wiki content
- **Filing protocol** — when and how to save conversation insights as synthesis pages
- **Rules** — what to touch, what not to touch, how to format pages

When an agent reads this skill file, it understands the full operational model of the wiki without additional prompting.

### The Operations Model

The wiki supports three core operations (detailed in `references/operations.md`):

1. **Ingest** — User provides a source → agent creates a source summary, extracts entities and concepts into dedicated pages, adds wikilinks, updates the index and log
2. **Query** — User asks a question → agent searches the wiki, reads relevant pages, synthesizes an answer with citations
3. **Process** — Lint checks for orphan pages, dead links, missing backlinks, stale content, and schema drift

## Project Structure

```
PersonalPedia/
├── README.md
├── SKILL.md                    # Agent skill — teaches AI how to operate the wiki
├── server/
│   ├── server.py               # MCP server (FastMCP) — 7 tools
│   └── pyproject.toml          # Dependencies: fastmcp>=3.2.0
├── assets/templates/           # Page templates for each type
│   ├── source.md
│   ├── entity.md
│   ├── concept.md
│   └── synthesis.md
├── references/
│   ├── schema.md               # Full schema: frontmatter fields, naming, linking rules
│   └── operations.md           # Ingest/query/process protocols in detail
├── scripts/
│   └── bootstrap.sh            # One-command wiki setup
└── wiki-example/               # Demo wiki with sample pages
    ├── index.md
    ├── overview.md
    ├── schema.md
    ├── log.md
    └── pages/
        ├── sources/
        ├── entities/
        ├── concepts/
        └── syntheses/
```

## Quick Start

### 1. Bootstrap a wiki

```bash
./scripts/bootstrap.sh ~/my-wiki
```

This creates the directory structure, schema, index, log, and overview files.

### 2. Start the MCP server

```bash
cd server
uv run server.py
```

The server reads from `WIKI_ROOT` (defaults to `~/projects/mypersonalpedia/wiki`). Set the environment variable to point at your wiki:

```bash
WIKI_ROOT=~/my-wiki uv run server.py
```

### 3. Connect an agent

Add the MCP server to your agent's configuration (e.g., Claude Desktop, Cursor). The agent can now use `wiki_index`, `wiki_read`, `wiki_write`, `wiki_search`, `wiki_query`, `wiki_log`, and `wiki_stats`.

For agents that support skill files, point them at `SKILL.md` to give them the full operational context.

### 4. Start ingesting

Give your agent a source — an article, a paper, a repo, a conversation transcript — and ask it to ingest. The agent will create structured pages, extract entities and concepts, add wikilinks, and update the index.

## Design Principles

- **Plain text, local files.** Everything is markdown with YAML frontmatter. No database, no embeddings store, no vendor lock-in. Your knowledge is yours.
- **AI operates, human directs.** The agent handles the mechanical work (summarizing, extracting, linking). You decide what to ingest and what to ask.
- **Structure over recall.** Unlike flat memory systems, PersonalPedia creates typed, interlinked pages. Knowledge is organized as a graph, not a pile.
- **MCP-native.** The wiki is exposed as tools, not files. Any MCP-compatible agent can interact with it without custom integration.
- **Schema evolves.** The schema is a living document. As patterns emerge, the schema grows to capture them.

## Built With

- [FastMCP](https://github.com/jlowin/fastmcp) — MCP server framework
- Python 3.14+
- Plain markdown + YAML frontmatter
- Obsidian-compatible (optional — the wiki works with any markdown editor)

## License

MIT
