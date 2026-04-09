---
title: Local-first architecture
type: concept
created: 2026-04-09
updated: 2026-04-09
sources: []
tags: [architecture, sync, offline, data]
aliases:
  - local-first
status: draft
---

# Local-first architecture

## Definition

An application architecture where the primary copy of data lives on the client device. The server exists for sync, backup, and coordination — not as the source of truth. Users can read and write without a network connection, and changes reconcile when connectivity returns.

## Discussion

Local-first design inverts the traditional client-server model. Instead of the server owning data and the client requesting it, the client owns its data and the server facilitates sharing. This has implications for latency (reads are instant), offline capability (full functionality without network), and conflict resolution (which becomes the central hard problem).

Frameworks like ElectricSQL, CRDTs, and sync engines are the enabling technology. The tradeoff is complexity: merge conflicts, schema evolution across disconnected clients, and security boundaries all become harder.

## Sources

_(No source pages yet — concept created from project experience.)_

## Related Concepts

- [[prompt-engineering]] — unrelated technically, but both represent design patterns that shift control toward the user/client

## Open Questions

- When does local-first complexity exceed its benefits for small teams?
- How do permission models work when the client has a full data copy?
