# Getting started

<!-- agent-hint
covers: install quebra_frases and split a text into words, sentences, paragraphs and chunks
source: quebra_frases/tokenization.py, quebra_frases/chunks.py, quebra_frases/tokens.py, pyproject.toml, test/test_chunking.py, test/test_tokenization.py
generated: no
verify: python3 docs/check_examples.py
see: docs/words.md, docs/sentences.md, docs/chunks.md
-->

This page installs quebra_frases and shows each kind of split once.

## Step 1: Install the package

```bash
uv pip install --prerelease=allow quebra_frases
```

Use `--prerelease=allow`, because release 0.3.7 does not have the word and sentence rules that these pages describe. The only dependency is `regex`.

## Step 2: Split a text into words

`word_tokenize` returns the words and the punctuation as separate tokens. A number keeps its decimal comma, and a time keeps its colon.

```python
>>> from quebra_frases import word_tokenize
>>> word_tokenize("O Dr. Silva pagou 2,50 € às 14:30. Custa $5, ou 20%! #FF0000 — fim")
['O', 'Dr', '.', 'Silva', 'pagou', '2,50', '€', 'às', '14:30', '.', 'Custa', '$', '5', ',', 'ou', '20', '%', '!', '#', 'FF0000', '—', 'fim']

```

To get the position of each token in the text, use `span_indexed_word_tokenize`. Each tuple holds the start offset, the end offset and the token.

```python
>>> from quebra_frases import span_indexed_word_tokenize
>>> span_indexed_word_tokenize("नमस्ते दुनिया")
[(0, 6, 'नमस्ते'), (7, 13, 'दुनिया')]

```

## Step 3: Split a text into sentences

`sentence_tokenize` does not split after an abbreviation such as "Dr." or "Sr.".

```python
>>> from quebra_frases import sentence_tokenize
>>> sentence_tokenize("Dr. Who arrived. He left.")
['Dr. Who arrived.', 'He left.']

```

[How a sentence boundary is decided](sentence-boundaries.md) gives every rule.

## Step 4: Split a text into paragraphs

`paragraph_tokenize` splits at blank lines. The blank lines stay at the end of the paragraph before them.

```python
>>> from quebra_frases import paragraph_tokenize
>>> paragraph_tokenize("\nfirst\n\nsecond")
['first\n\n', 'second']

```

## Step 5: Cut a text at keywords

`chunk` cuts a text at each keyword you give it. The keywords stay in the result as chunks of their own.

```python
>>> from quebra_frases import chunk
>>> chunk("sometimes i develop stuff for mycroft, mycroft is FOSS!", ["mycroft"])
['sometimes i develop stuff for', 'mycroft', ',', 'mycroft', 'is FOSS!']

```

## Step 6: Compare sample sentences

`get_common_chunks` returns the runs of words that are all in every sample. The run itself can differ between samples when the word order differs. `get_exclusive_chunks` returns the runs of words that are each in only one sample. Both return a set, so the examples sort the result.

```python
>>> from quebra_frases import get_common_chunks, get_exclusive_chunks
>>> samples = ["tell me what do you dream about",
...            "tell me what did you dream about",
...            "tell me what are your dreams about",
...            "tell me what were your dreams about"]
>>> sorted(get_common_chunks(samples))
['about', 'tell me what']
>>> sorted(get_exclusive_chunks(samples))
['are', 'did', 'do', 'were']

```

## Which split to use

The word, sentence, paragraph and whitespace functions form families. Each of these families has a plain form, a form with `char_indexed_` in front that returns `(start, text)`, and a form with `span_indexed_` in front that returns `(start, end, text)`. `chunk` has no such forms. Use `find_spans` to get the positions of the delimiters.

```mermaid
flowchart LR
    text["text"] --> para["paragraph_tokenize<br/>cut at blank lines"]
    text --> sent["sentence_tokenize<br/>cut at sentence boundaries"]
    text --> word["word_tokenize<br/>words and punctuation"]
    text --> space["empty_space_tokenize<br/>runs that are not whitespace"]
    text --> chunk["chunk(text, delimiters)<br/>cut at your delimiters"]
    para -.-> sent
    sent -.-> word
```

*Figure: one text enters each function on its own. The dotted arrows show a way to combine them: split a paragraph into sentences, and a sentence into words.*

## Next steps

Each family of functions has its own page. Start with [Words](words.md), or go to the [API reference](api.md) for the full list of names.

---

[Home](index.md) · [Next →](words.md)
