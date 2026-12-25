# quebra_frases documentation

<!-- agent-hint
covers: one headline number, a quickstart and the reading order of the docs pages
source: quebra_frases/tokenization.py, docs/figures/timings.tsv, test/
generated: no
verify: python3 docs/check_examples.py
see: readme.md, docs/getting-started.md
-->

quebra_frases cuts text into words, sentences and paragraphs, and tells you where each piece is.

On a text of 1,000,000 characters, the sentence splitter takes 258 ms. [Performance](performance.md) gives the method.

## Quickstart

[The README](../readme.md) gives the install command. Each span is `(start, end, text)`.

```python
>>> from quebra_frases import span_indexed_sentence_tokenize
>>> span_indexed_sentence_tokenize("One.  Two. Three.")
[(0, 4, 'One.'), (6, 10, 'Two.'), (11, 17, 'Three.')]

```

## Pages

Read the pages in this order.

| Page | What you get there |
| --- | --- |
| [Getting started](getting-started.md) | Install the package and run each kind of split once. |
| [Words](words.md) | What one word token is, and what the word tokenizer guarantees. |
| [Sentences](sentences.md) | The sentence functions, the whitespace between sentences, and what they guarantee. |
| [How a sentence boundary is decided](sentence-boundaries.md) | Every rule that keeps or rejects a split point, the lists, their sources and the limits. |
| [Paragraphs](paragraphs.md) | How blank lines split a text into paragraphs. |
| [Whitespace](whitespace.md) | The split on whitespace runs, and the whitespace runs themselves. |
| [Chunks](chunks.md) | Cut a string or a list at the delimiters you give. |
| [Comparing samples](comparing-samples.md) | Find the words and word runs that sample sentences share or do not share. |
| [Empty text, wrong types and long text](inputs.md) | What each splitter returns for empty text, for a value that is not a string, and for no delimiters. |
| [Performance](performance.md) | How the time of each splitter grows with the length of the text, and how to measure it. |
| [API reference](api.md) | Every public function, with its signature and return value. |
