---
title: Prompt engineering
type: concept
created: 2026-04-09
updated: 2026-04-09
sources:
  - the-architecture-of-attention
tags: [ai, llm, methodology]
aliases:
  - prompting
status: draft
---

# Prompt engineering

## Definition

The practice of designing inputs to large language models to steer their behavior toward desired outputs. This includes instruction formatting, few-shot examples, chain-of-thought elicitation, system prompts, and structured output constraints.

## Discussion

Prompt engineering sits at the boundary between using a model and understanding it. At one level, it's a practical skill — knowing that "think step by step" improves reasoning accuracy. At another, it reveals something about how [[transformer]] attention patterns respond to input structure: the model's behavior is shaped by the statistical patterns in its context window, and prompt design manipulates those patterns.

The field is evolving rapidly. What works for one model version may not work for the next. The most durable prompt engineering principles tend to be about clarity, structure, and explicit constraints rather than clever tricks.

## Sources

- [[the-architecture-of-attention]] — discusses how attention patterns respond to input structure

## Related Concepts

- [[local-first-architecture]] — orthogonal domain, but both concern design decisions that shape system behavior

## Open Questions

- Will prompt engineering remain a distinct skill as models improve, or will it be absorbed into normal software specification?
- How should prompt engineering be tested and version-controlled in production systems?
