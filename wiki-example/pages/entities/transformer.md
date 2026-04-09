---
title: Transformer
type: entity
created: 2026-04-09
updated: 2026-04-09
sources:
  - the-architecture-of-attention
tags: [architecture, deep-learning, nlp]
aliases:
  - transformers
status: draft
---

# Transformer

## Overview

The transformer is a neural network architecture introduced in "Attention Is All You Need" (Vaswani et al., 2017). It replaced recurrent and convolutional approaches as the dominant architecture for language modeling, and has since expanded into vision, audio, and multimodal domains. Its core innovation is the self-attention mechanism, which allows every position in a sequence to attend to every other position in parallel.

## Key Facts

| Fact | Detail |
|------|--------|
| Introduced | 2017, Google Brain / Google Research |
| Core mechanism | Multi-head self-attention |
| Scaling constraint | Quadratic in sequence length |
| Variants | GPT (decoder-only), BERT (encoder-only), T5 (encoder-decoder) |

## Appears In

- [[the-architecture-of-attention]] — detailed walkthrough of the attention mechanism

## Related

- [[prompt-engineering]] — techniques for steering transformer behavior through input design
