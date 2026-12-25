# Whitespace

<!-- agent-hint
covers: the functions that split on whitespace runs and the function that returns the whitespace runs
source: quebra_frases/tokenization.py:span_indexed_empty_space_tokenize, quebra_frases/tokenization.py:get_empty_spans, test/test_chunking.py:test_empty, test/test_chunking.py:TestReportedDefects, test/test_span_invariants.py:test_empty_space_spans
generated: no
verify: python3 docs/check_examples.py
see: docs/words.md, docs/paragraphs.md, docs/api.md
-->

This page explains the functions that split a text on whitespace only, and the function that returns the whitespace itself. Use them when punctuation must stay attached to its word.

## Split on whitespace

The three functions find the same pieces: the runs of characters that are not whitespace. They differ only in the shape of each item.

| Function | One item |
| --- | --- |
| `empty_space_tokenize(input_string)` | the piece |
| `char_indexed_empty_space_tokenize(input_string)` | `(start, piece)` |
| `span_indexed_empty_space_tokenize(input_string)` | `(start, end, piece)` |

A whitespace run of any width and any mix of spaces, tabs and line breaks separates two pieces. The pieces are the same as those of `str.split()` with no argument, and `test_empty_space_spans` checks this. No piece holds whitespace, and punctuation stays in the piece, unlike in [Words](words.md). The end offset is exclusive, so `text[start:end]` gives the piece back.

```python
>>> from quebra_frases import empty_space_tokenize, char_indexed_empty_space_tokenize, span_indexed_empty_space_tokenize
>>> text = "this is a   string with  many \t spaces and \n\r\t\r stuff"
>>> empty_space_tokenize(text)
['this', 'is', 'a', 'string', 'with', 'many', 'spaces', 'and', 'stuff']
>>> char_indexed_empty_space_tokenize(text)
[(0, 'this'), (5, 'is'), (8, 'a'), (12, 'string'), (19, 'with'), (25, 'many'), (32, 'spaces'), (39, 'and'), (48, 'stuff')]
>>> span_indexed_empty_space_tokenize(text)
[(0, 4, 'this'), (5, 7, 'is'), (8, 9, 'a'), (12, 18, 'string'), (19, 23, 'with'), (25, 29, 'many'), (32, 38, 'spaces'), (39, 42, 'and'), (48, 53, 'stuff')]

```

## Get the whitespace runs

`get_empty_spans(input_string)` returns each whitespace run as `(start, end, run)`. The end offset is exclusive, so `text[start:end]` gives the run back.

```python
>>> from quebra_frases import get_empty_spans
>>> get_empty_spans("hello  world  ")
[(5, 7, '  '), (12, 14, '  ')]
>>> get_empty_spans("  a")
[(0, 2, '  ')]

```

---

[← Prev](paragraphs.md) · [Home](index.md) · [Next →](chunks.md)
