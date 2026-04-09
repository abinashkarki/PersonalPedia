"""
Personal Wiki MCP Server

Exposes a personal wiki as MCP tools that any agent can connect to.
Tools: wiki_index, wiki_read, wiki_write, wiki_search, wiki_ingest, wiki_query
"""

from __future__ import annotations

import os
import re
from datetime import date
from pathlib import Path

from fastmcp import FastMCP

WIKI_ROOT = Path(os.environ.get("WIKI_ROOT", os.path.expanduser("~/projects/mypersonalpedia/wiki")))
PAGES_DIR = WIKI_ROOT / "pages"
SOURCES_DIR = PAGES_DIR / "sources"
ENTITIES_DIR = PAGES_DIR / "entities"
CONCEPTS_DIR = PAGES_DIR / "concepts"
SYNTHESES_DIR = PAGES_DIR / "syntheses"

mcp = FastMCP(
    "personal-wiki",
    instructions=(
        "A persistent, interlinked personal knowledge base. "
        "Use wiki_index to discover pages, wiki_read to read them, "
        "wiki_search to find relevant content, wiki_query to ask questions, "
        "wiki_write to create/update pages, and wiki_ingest to process new sources."
    ),
)


def _slugify(text: str) -> str:
    slug = text.lower().strip()
    slug = re.sub(r"[^a-z0-9\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"-+", "-", slug).strip("-")
    return slug


def _find_page(name: str) -> Path | None:
    """Find a page by name across all subdirectories."""
    slug = _slugify(name)
    for subdir in [SOURCES_DIR, ENTITIES_DIR, CONCEPTS_DIR, SYNTHESES_DIR, WIKI_ROOT]:
        candidate = subdir / f"{slug}.md"
        if candidate.exists():
            return candidate
    for md in PAGES_DIR.rglob("*.md"):
        if md.stem == slug:
            return md
    return None


def _page_type_from_path(path: Path) -> str:
    rel = path.relative_to(WIKI_ROOT)
    parts = rel.parts
    if "sources" in parts:
        return "source"
    if "entities" in parts:
        return "entity"
    if "concepts" in parts:
        return "concept"
    if "syntheses" in parts:
        return "synthesis"
    return "overview"


def _all_pages() -> list[dict]:
    pages = []
    for md in PAGES_DIR.rglob("*.md"):
        pages.append({
            "name": md.stem,
            "type": _page_type_from_path(md),
            "path": str(md.relative_to(WIKI_ROOT)),
        })
    for f in ["index.md", "overview.md", "schema.md", "log.md"]:
        p = WIKI_ROOT / f
        if p.exists():
            pages.append({"name": p.stem, "type": "overview", "path": f})
    return sorted(pages, key=lambda x: (x["type"], x["name"]))


@mcp.tool()
def wiki_index() -> str:
    """List all pages in the wiki with their names and types."""
    pages = _all_pages()
    lines = [f"# Wiki Index ({len(pages)} pages)\n"]
    current_type = None
    for p in pages:
        if p["type"] != current_type:
            current_type = p["type"]
            lines.append(f"\n## {current_type.title()}s\n")
        lines.append(f"- {p['name']} ({p['path']})")
    return "\n".join(lines)


@mcp.tool()
def wiki_read(page_name: str) -> str:
    """Read a wiki page by name. Returns the full markdown content."""
    path = _find_page(page_name)
    if path is None:
        return f"Page not found: {page_name}"
    return path.read_text(encoding="utf-8")


@mcp.tool()
def wiki_write(page_name: str, content: str, page_type: str = "synthesis", directory: str = "") -> str:
    """Create or update a wiki page.

    Args:
        page_name: The page name (will be slugified for filename).
        content: Full markdown content including YAML frontmatter.
        page_type: One of: source, entity, concept, synthesis. Determines target directory.
        directory: Override directory path relative to wiki root (optional).
    """
    slug = _slugify(page_name)
    if directory:
        target_dir = WIKI_ROOT / directory
    else:
        type_dirs = {
            "source": SOURCES_DIR,
            "entity": ENTITIES_DIR,
            "concept": CONCEPTS_DIR,
            "synthesis": SYNTHESES_DIR,
        }
        target_dir = type_dirs.get(page_type, SYNTHESES_DIR)

    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / f"{slug}.md"
    existing = _find_page(page_name)
    if existing and existing != target:
        target = existing

    target.write_text(content, encoding="utf-8")
    return f"Written: {target.relative_to(WIKI_ROOT)}"


@mcp.tool()
def wiki_search(query: str, max_results: int = 10) -> str:
    """Search wiki pages by keyword. Returns matching page names and snippets.

    Args:
        query: Search terms (case-insensitive).
        max_results: Maximum number of results to return.
    """
    query_lower = query.lower()
    terms = query_lower.split()
    results = []

    for md in list(PAGES_DIR.rglob("*.md")) + [WIKI_ROOT / "overview.md"]:
        try:
            text = md.read_text(encoding="utf-8")
        except Exception:
            continue

        text_lower = text.lower()
        score = sum(text_lower.count(term) for term in terms)
        if score == 0:
            continue

        if md.stem.lower() in query_lower or query_lower in md.stem.lower():
            score += 50

        snippet = _extract_snippet(text, terms)
        results.append({
            "name": md.stem,
            "type": _page_type_from_path(md) if str(md).startswith(str(PAGES_DIR)) else "overview",
            "score": score,
            "snippet": snippet,
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    results = results[:max_results]

    if not results:
        return f"No results for: {query}"

    lines = [f"# Search: {query} ({len(results)} results)\n"]
    for r in results:
        lines.append(f"## [[{r['name']}]] ({r['type']}, score: {r['score']})")
        lines.append(f"{r['snippet']}\n")
    return "\n".join(lines)


def _extract_snippet(text: str, terms: list[str], context_chars: int = 200) -> str:
    text_lower = text.lower()
    body = text
    frontmatter_end = text.find("---", 4)
    if frontmatter_end > 0:
        body = text[frontmatter_end + 3:]

    best_pos = -1
    for term in terms:
        pos = body.lower().find(term)
        if pos >= 0:
            best_pos = pos
            break

    if best_pos < 0:
        return body[:context_chars].strip() + "..."

    start = max(0, best_pos - context_chars // 2)
    end = min(len(body), best_pos + context_chars // 2)
    snippet = body[start:end].strip()
    if start > 0:
        snippet = "..." + snippet
    if end < len(body):
        snippet = snippet + "..."
    return snippet


@mcp.tool()
def wiki_query(question: str) -> str:
    """Answer a question using wiki content.

    Searches the wiki, reads the most relevant pages, and returns them
    as context for the agent to synthesize an answer.

    Args:
        question: A natural language question about wiki contents.
    """
    search_result = wiki_search(question, max_results=5)

    page_names = re.findall(r"\[\[([^\]]+)\]\]", search_result)
    context_pages = []
    for name in page_names[:5]:
        content = wiki_read(name)
        if not content.startswith("Page not found"):
            context_pages.append(f"## [[{name}]]\n{content}")

    if not context_pages:
        return f"No relevant wiki content found for: {question}"

    header = f"# Wiki context for: {question}\n\nFound {len(context_pages)} relevant pages.\n\n---\n\n"
    return header + "\n\n---\n\n".join(context_pages)


@mcp.tool()
def wiki_log(entry: str, operation: str = "note") -> str:
    """Append an entry to the wiki log.

    Args:
        entry: Description of what was done.
        operation: Operation type (ingest, query, lint, note).
    """
    log_path = WIKI_ROOT / "log.md"
    today = date.today().isoformat()
    log_entry = f"\n## [{today}] {operation} | {entry.split(chr(10))[0][:80]}\n{entry}\n\n---\n"

    existing = log_path.read_text(encoding="utf-8")
    marker = "---\n\n##"
    insert_pos = existing.find(marker)
    if insert_pos >= 0:
        new_content = existing[:insert_pos] + "---\n" + log_entry + "\n##" + existing[insert_pos + len(marker):]
    else:
        new_content = existing.rstrip() + "\n" + log_entry

    log_path.write_text(new_content, encoding="utf-8")
    return f"Logged: [{today}] {operation}"


@mcp.tool()
def wiki_stats() -> str:
    """Get wiki statistics: page counts by type, total size, recent activity."""
    pages = _all_pages()
    type_counts: dict[str, int] = {}
    for p in pages:
        type_counts[p["type"]] = type_counts.get(p["type"], 0) + 1

    total_bytes = sum(f.stat().st_size for f in PAGES_DIR.rglob("*.md"))

    log_path = WIKI_ROOT / "log.md"
    recent_entries = []
    if log_path.exists():
        for line in log_path.read_text().split("\n"):
            if line.startswith("## ["):
                recent_entries.append(line)
                if len(recent_entries) >= 5:
                    break

    lines = [
        "# Wiki Statistics\n",
        f"**Total pages:** {len(pages)}",
        f"**Total size:** {total_bytes / 1024:.1f} KB\n",
        "## Pages by type\n",
    ]
    for t, c in sorted(type_counts.items()):
        lines.append(f"- {t}: {c}")

    if recent_entries:
        lines.append("\n## Recent activity\n")
        for e in recent_entries:
            lines.append(f"- {e[3:]}")

    return "\n".join(lines)


if __name__ == "__main__":
    mcp.run()
