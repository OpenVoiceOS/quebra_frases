# Chunks

<!-- agent-hint
covers: how chunk, find_spans and chunk_list cut a text or a token list at the delimiters a caller gives
source: quebra_frases/chunks.py:chunk, quebra_frases/chunks.py:find_spans, quebra_frases/chunks.py:chunk_list, test/test_chunking.py:test_chunk, test/test_chunking.py:TestReportedDefects, test/test_chunking.py:TestTokenizerEdges
generated: no
verify: python3 docs/check_examples.py
see: docs/comparing-samples.md, docs/api.md
-->

This page explains the three functions that cut at delimiters you give: `chunk` cuts a string, `find_spans` locates the delimiters in a string, and `chunk_list` cuts a list.

## Cut a string: chunk

`chunk(text, delimiters, strip=True)` cuts the text at each match of a delimiter. The delimiters stay in the result as chunks of their own.

```python
>>> from quebra_frases import chunk
>>> chunk("sometimes i develop stuff for mycroft, mycroft is FOSS!", ["mycroft"])
['sometimes i develop stuff for', 'mycroft', ',', 'mycroft', 'is FOSS!']

```

With `strip=True`, the function strips the whitespace from each chunk and drops the chunks that are empty. With `strip=False`, it returns the pieces as they are, empty strings included.

```python
>>> from quebra_frases import chunk
>>> chunk("+ab+", ["", "+"], strip=False)
['', '+', 'ab', '+', '']

```

A delimiter is a literal string, not a regular expression. The function escapes each delimiter, so "." matches only a period, and "+" or "(" does not raise an error.

```python
>>> from quebra_frases import chunk
>>> chunk("a.b|c", ["."])
['a', '.', 'b|c']
>>> chunk("a+b", ["+"])
['a', '+', 'b']

```

Empty strings in the delimiter list are ignored. With no remaining delimiters, the text is one chunk.

```python
>>> from quebra_frases import chunk
>>> chunk("ab", [])
['ab']
>>> chunk("ab+cd", ("", "+", ""))
['ab', '+', 'cd']

```

A delimiter matches anywhere in the text, also inside a word. At one position, the first delimiter in the list that matches wins.

## Locate the delimiters: find_spans

`find_spans(text, samples)` returns a list of `(start, end, sample)`, one item for each match of a sample string in the text. Matches do not overlap, and the first sample in the list that matches at a position wins. It cuts the text the same way as `chunk(text, samples, strip=False)`. Do not put an empty string in `samples`, because it can add spans of length zero.

## Cut a list: chunk_list

`chunk_list(some_list, delimiters)` groups the items between the delimiters. Unlike `chunk`, it drops the delimiters, and it returns no empty groups.

```python
>>> from quebra_frases import chunk_list
>>> chunk_list(['A', 'WORD', 'B', 'C', 'WORD', 'D'], ['WORD'])
[['A'], ['B', 'C'], ['D']]

```

---

[← Prev](whitespace.md) · [Home](index.md) · [Next →](comparing-samples.md)
