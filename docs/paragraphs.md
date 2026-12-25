# Paragraphs

<!-- agent-hint
covers: what paragraph_tokenize and its indexed forms return, where blank lines go, and the offsets of the spans
source: quebra_frases/tokenization.py:paragraph_tokenize, quebra_frases/tokenization.py:span_indexed_paragraph_tokenize, test/test_chunking.py:test_paragraph, test/test_chunking.py:test_paragraph_spans_after_leading_blank_lines
generated: no
verify: python3 docs/check_examples.py
see: docs/sentences.md, docs/whitespace.md, docs/api.md
-->

This page explains the paragraph splitter: the three functions, where the blank lines go, and what a caller can rely on.

## The three functions

The three functions find the same paragraphs. They differ only in the shape of each item.

| Function | One item |
| --- | --- |
| `paragraph_tokenize(input_string)` | the paragraph |
| `char_indexed_paragraph_tokenize(input_string)` | `(start, paragraph)` |
| `span_indexed_paragraph_tokenize(input_string)` | `(start, end, paragraph)` |

```python
>>> from quebra_frases import paragraph_tokenize, char_indexed_paragraph_tokenize, span_indexed_paragraph_tokenize
>>> text = "This is a paragraph!\n\t\nThis is another one.\t\n\tUsing multiple lines\t   \n     \n\tparagraph 3 says goodbye"
>>> paragraph_tokenize(text)
['This is a paragraph!\n\t\n', 'This is another one.\t\n\tUsing multiple lines\t   \n     \n', '\tparagraph 3 says goodbye']
>>> char_indexed_paragraph_tokenize(text)
[(0, 'This is a paragraph!\n\t\n'), (23, 'This is another one.\t\n\tUsing multiple lines\t   \n     \n'), (77, '\tparagraph 3 says goodbye')]
>>> span_indexed_paragraph_tokenize(text)
[(0, 23, 'This is a paragraph!\n\t\n'), (23, 77, 'This is another one.\t\n\tUsing multiple lines\t   \n     \n'), (77, 102, '\tparagraph 3 says goodbye')]

```

## How the text splits

The splitter cuts the text into lines with `str.splitlines(True)`, so each line keeps its line ending. A blank line is a line that holds only whitespace. A run of lines that are not blank is a paragraph. A run of blank lines stays at the end of the paragraph before it, so the paragraphs keep every character from the first paragraph on.

Blank lines at the start of the text come before any paragraph. The splitter drops them. A text that holds only whitespace gives an empty list.

```python
>>> from quebra_frases import paragraph_tokenize
>>> paragraph_tokenize("\nfirst\n\nsecond")
['first\n\n', 'second']

```

## What a caller can rely on

When the text does not start with a blank line, the paragraphs joined together give the text back. The spans give the true position of each paragraph, and `text[start:end]` equals the paragraph. This is also true when the text starts with blank lines: the first span starts after them.

```python
>>> from quebra_frases import span_indexed_paragraph_tokenize
>>> span_indexed_paragraph_tokenize("\n\nfoo\n\nbar")
[(2, 7, 'foo\n\n'), (7, 10, 'bar')]

```

---

[← Prev](sentence-boundaries.md) · [Home](index.md) · [Next →](whitespace.md)
