# InferTab

**See what happens inside a language model when it writes the next word.** Change one thing, and watch the work change.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/keep-or-rebuild.png">
  <img alt="Two ways to write the next word, side by side, over six words. Rebuilding the past builds every block again each time: 51 blocks. Keeping finished work builds one new block at a time and takes the rest from a shelf: 11 blocks." src="docs/images/keep-or-rebuild.webp">
</picture>

Same model, same sentence, same answer, and 51 blocks of work against 11. On the left it works everything out again for each new word. On the right it keeps what it already worked out. That shelf is called a **KV cache**, and it's why chatbots don't slow to a crawl on long answers.

## Three small experiments

| | The question | What you do |
|---|---|---|
| 1 | [Why keep a cache at all?](docs/inference/why-kv-cache.md) | Rebuild the past, then keep it, and count the difference |
| 2 | [Why are reading and writing different jobs?](docs/inference/prefill-vs-decode.md) | Click a word and see which earlier words it may look at |
| 3 | [Why can a step do little math and still be slow?](docs/inference/arithmetic-vs-memory.md) | Change the length and watch the math pile and the data pile |

Each one is written from scratch in Python and saves what it did to a file. The page replays that file, so the numbers come from a real run. Both ways must give the same words and the same raw scores, and a test checks it.

## Run it

Needs Python 3.9+ with PyTorch, and Node 18+. No GPU and no model downloads.

```bash
cd apps/web && npm install && npm run dev     # http://localhost:3000

cd experiments/01-why-kv-cache
python3 run.py --prompt "the cat sat on the mat" --max-new-tokens 6
python3 -m pytest -q
```

## What it doesn't show

The model here is a toy, 16 numbers wide. It shows which work repeats, not how fast a real model runs. [How the numbers are counted](docs/inference/educational-measurements.md).

## More

- [Repository map and what comes next](docs/repository-map.md)
- [How this lines up with the Scaling Book](docs/inference/scaling-book.md)
- [Contributing](CONTRIBUTING.md) · MIT licence
