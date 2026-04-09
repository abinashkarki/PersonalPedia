# Operations Reference

Detailed protocols for the three metabolic operations.

## Ingest Protocol

**Trigger**: user provides a source (file, URL, paste) and asks to ingest it.

### Steps

1. **Read** the source in full. If it's too long, read in chunks.

2. **Create source summary page** in `pages/sources/`:
   - Use the source template from `assets/templates/source.md`
   - Fill all frontmatter fields
   - Write a 2–5 paragraph summary
   - Extract key claims as a bulleted list
   - List entities and concepts mentioned

3. **For each entity** mentioned in the source:
   - If entity page exists → read it, integrate new information, update
     `updated` date and `sources` list
   - If entity page doesn't exist → create it using entity template
   - Add backlink to the source page

4. **For each concept** discussed:
   - If concept page exists → read it, integrate, update
   - If concept page doesn't exist → create it using concept template
   - Add backlink to the source page

5. **Cross-reference**: scan touched pages for links to other existing pages.
   Add `[[wikilinks]]` wherever a reference is natural. Ensure bidirectional
   linking.

6. **Update index.md**: add or update entries for all new/changed pages.

7. **Update overview.md**: if the source introduces a new major theme or shifts
   the big picture, revise the overview. If it's a minor addition, skip this.

8. **Append to log.md**: add an entry at the top of the log body (below the
   frontmatter and heading) with the date, operation type, source title, and
   list of pages touched.

### Ingest Guidelines

- Prefer updating existing pages over creating new ones. Two sources about the
  same entity should result in one richer entity page, not two.
- When new information contradicts existing content, don't silently overwrite.
  Add a `> [!contradiction]` callout noting both claims and their sources.
- Stub pages are fine. If an entity is mentioned but not the focus, create a
  minimal page with `status: stub` and move on.
- Don't ask what to emphasize. Summarize faithfully. If editorial judgment is
  needed, add a `> [!note]` and move on.

## Process Protocol

**Trigger**: user asks to lint, maintain, health-check, synthesize, or tidy.

### Lint Check

Read `index.md` and scan pages for:

| Issue | Detection | Fix |
|-------|-----------|-----|
| Orphan pages | Pages with 0 inbound links | Add links from related pages |
| Dead links | `[[wikilinks]]` pointing to nonexistent pages | Create stub pages or fix the link |
| Missing backlinks | A links to B but B doesn't link to A | Add the backlink |
| Stale pages | `updated` date is old + newer sources exist on the topic | Update the page |
| Contradictions | `> [!contradiction]` callouts unresolved | Flag for user or attempt resolution |
| Gaps | `> [!gap]` callouts | Suggest sources to fill them |
| Frontmatter issues | Missing required fields | Add them |
| Index drift | Pages exist but aren't in index.md | Add to index |

Report findings as a bulleted list. Fix mechanical issues (missing backlinks,
index drift, frontmatter) immediately. Flag substantive issues (contradictions,
stale claims) for the user.

### Synthesize

Create new pages that connect existing knowledge:

- **Comparison tables**: when multiple entities or concepts can be compared
- **Timelines**: when events have a chronological dimension
- **Thematic overviews**: when enough concept pages exist to see a pattern
- **Filed query answers**: when a user's question produced a valuable answer

Synthesis pages go in `pages/syntheses/`. Always update `index.md` and `log.md`.

### Schema Evolution

When new patterns emerge during maintenance:

1. Identify the pattern (e.g. "we keep adding a `difficulty` field to concept pages")
2. Update `schema.md` to codify it
3. Log the schema change in `log.md`

## Excrete Protocol

### Query

**Trigger**: user asks a question about wiki contents.

1. Read `index.md` to find relevant pages
2. Read the relevant pages
3. Synthesize an answer with `[[wikilink]]` citations
4. If the answer is substantive and reusable, offer to file it as a synthesis page

### Export

**Trigger**: user wants to provide wiki context to another agent or tool.

1. Identify which pages are relevant to the target task
2. Assemble them into a single markdown document or a directory bundle
3. Place in `artifacts/` with a descriptive filename
4. Log the export

### Context Bundle Format

When exporting for another agent:

```markdown
# Context Bundle: [Topic]
Generated: YYYY-MM-DD
Source wiki: [wiki path]
Pages included: N

---

## [Page Title 1]
[Full page content]

---

## [Page Title 2]
[Full page content]

---

(etc.)
```

This gives the consuming agent a self-contained knowledge packet without
needing access to the full wiki.
