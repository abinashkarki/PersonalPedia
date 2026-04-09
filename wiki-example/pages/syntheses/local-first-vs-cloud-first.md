---
title: Local-first vs Cloud-first
type: synthesis
created: 2026-04-09
updated: 2026-04-09
sources: []
tags: [architecture, comparison, data]
---

# Local-first vs Cloud-first

## Context

After working with both approaches across different projects, this synthesis compares
local-first and cloud-first architectures to clarify when each makes sense.

## Analysis

| Dimension | Local-first | Cloud-first |
|-----------|------------|-------------|
| Latency | Instant reads/writes | Network-dependent |
| Offline | Full functionality | Degraded or none |
| Conflict resolution | Client-side (CRDTs, merge) | Server-side (last-write-wins or locking) |
| Security boundary | Data on client device | Data on server |
| Complexity | High (sync, merge, schema evolution) | Lower (single source of truth) |
| Best for | Mobile, collaborative, intermittent connectivity | Web apps, admin tools, data-heavy dashboards |

The key insight is that local-first is not universally better — it trades server complexity for client complexity. For applications where offline use and instant responsiveness are core requirements (e.g., mobile bill-splitting, note-taking, collaborative editing), the tradeoff is worth it. For applications where data integrity and centralized control matter more (e.g., financial reporting, compliance), cloud-first remains simpler and safer.

[[local-first-architecture]] as a concept is maturing but still lacks standardized tooling for conflict resolution at scale. [[fastapi]] and similar server frameworks remain the pragmatic choice for most production systems today.

## Sources Consulted

- [[local-first-architecture]]
- [[fastapi]]

## Open Questions

- Will sync engines mature enough to make local-first the default for mobile apps?
- How do subscription/payment systems (inherently server-authoritative) coexist with local-first data?
