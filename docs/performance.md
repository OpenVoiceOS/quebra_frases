# Performance

<!-- agent-hint
covers: how long four splitters take for texts of 1,000 to 1,000,000 characters, and how to measure it
source: scripts/docs_figures.py, docs/figures/timings.tsv
generated: no, but docs/figures/timing-by-length.svg comes from scripts/docs_figures.py and docs/figures/timings.tsv from its --measure run. Edit the script, not the output
verify: python3 docs/check_examples.py
see: docs/inputs.md, docs/words.md, docs/sentences.md
-->

This page shows how the time of each splitter grows with the length of the text, and how to measure it on your machine. The numbers come from one machine, so read the shape, not the digits.

## Time grows with the length

The figure times four splitters on texts of 1,000 to 1,000,000 characters. The text repeats one paragraph of three sentences. The paragraph holds abbreviations, a decimal number, a time, a question and an exclamation.

![Lines on a log-log scale of the median milliseconds for texts of 1,000 to 1,000,000 characters. At 1,000 characters: sentence 0.27, word 0.2, empty_space 0.057, paragraph 0.0075. At 1,000,000 characters: sentence 258, word 192, empty_space 83.4, paragraph 7.27.](figures/timing-by-length.svg)

*Figure: the median of 5 runs for each splitter. Each line rises by about a factor of 10 for each factor of 10 in length, so the cost for each character stays about the same.*

`scripts/docs_figures.py` makes this figure from `docs/figures/timings.tsv`.

## Measure on your machine

Install the package from your checkout. Then run this command from the root of the checkout:

```bash
python scripts/docs_figures.py --measure
```

The command times each splitter 5 times on each length, and writes `docs/figures/timings.tsv`. Run `python scripts/docs_figures.py` to draw the figure from that file.

---

[← Prev](inputs.md) · [Home](index.md) · [Next →](api.md)
