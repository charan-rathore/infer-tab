# Repository map

| Path | Role |
| --- | --- |
| `experiments/01-why-kv-cache/` | Why a KV cache exists. |
| `experiments/02-prefill-vs-decode/` | Why prefill and decode have different shapes. |
| `experiments/03-arithmetic-vs-memory/` | Why little new arithmetic can still be slow. |
| `packages/trace-schema/` | Shared JSON shape for every future experiment. |
| `apps/web/` | Next.js visualizer. Consumes traces only. |
| `docs/git/` | How Git actually moves state (working tree → index → objects → remote). |
| `docs/inference/` | What this experiment teaches, and what it does **not** prove. |
| `research/` | Papers we may explore later. Nothing here is implemented yet. |

`experiment → trace.json → visualization`. The web app never owns the inference math. Python writes a JSON trace, and the page only reads it.

Typing your own sentence runs the Python experiment on your machine, with no cloud. If Python isn't available, the page says so and shows the committed sample.

## Educational measurements vs production inference

This repo records wall-clock time and **K/V row counts** on a **16-dimensional toy model**, and later **symbolic attention FLOPs** plus **logical tensor bytes**. That is enough to see *which K/V work is repeated* and *how much math we get per byte we need available*. It is **not** a claim about production LLM speed.

Production KV caches matter because real models have thousands of dimensions, thousands of tokens, and are limited by GPU memory bandwidth - not because a laptop timer said so. See [docs/inference/educational-measurements.md](inference/educational-measurements.md).

## What is deliberately not here yet

Roofline plots, KV eviction, compression, PagedAttention, prefix caching, quantization, speculative decoding, batching, scheduling, and distributed inference. Those are later phases. The research log in [`research/papers.md`](../research/papers.md) only records directions.
