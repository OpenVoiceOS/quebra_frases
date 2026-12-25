# Empty text, wrong types and long text

<!-- agent-hint
covers: what each splitter returns for empty text and for whitespace-only text, what a non-string does, and how a long text behaves
source: quebra_frases/tokenization.py, quebra_frases/chunks.py, test/test_chunking.py:TestTokenizerEdges
generated: no
verify: python3 docs/check_examples.py
see: docs/words.md, docs/sentences.md, docs/performance.md
-->

This page shows what the splitters do with input at the edges. The edges are empty text, a value that is not a string, and no delimiters.

## Empty text and whitespace

| Function | Empty text | Text of whitespace only |
| --- | --- | --- |
| `word_tokenize(input_string)` | empty list | empty list |
| `paragraph_tokenize(input_string)` | empty list | empty list |
| `empty_space_tokenize(input_string)` | empty list | empty list |
| `sentence_tokenize(input_string)` | one empty string | the text as one item |

## Text that is not a string

Pass a `str`. The functions do not check the type of the input, so the error depends on the function. `paragraph_tokenize(None)` raises `AttributeError`, because it calls `str.splitlines`. `word_tokenize(None)` and `sentence_tokenize(None)` pass the value to a regular expression, which raises `TypeError`.

## Chunks with no delimiters

`chunk` returns the whole text as one chunk when the delimiter list is empty.

```python
>>> from quebra_frases import chunk
>>> chunk("ab", [], strip=False)
['ab']

```

With `strip=True`, the function also strips the whitespace at both ends of that chunk, and an empty text gives an empty list.

## Long text

[Performance](performance.md) gives the measured times of four splitters for texts of up to 1,000,000 characters.

---

[← Prev](comparing-samples.md) · [Home](index.md) · [Next →](performance.md)
