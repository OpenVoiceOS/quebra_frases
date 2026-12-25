# Sentences

<!-- agent-hint
covers: what sentence_tokenize and its indexed forms return, what happens to the whitespace between sentences, and what the tests guarantee
source: quebra_frases/tokenization.py:sentence_tokenize, quebra_frases/tokenization.py:span_indexed_sentence_tokenize, test/test_tokenization.py:TestSentenceTokenize, test/test_chunking.py:test_sentence
generated: no
verify: python3 docs/check_examples.py
see: docs/sentence-boundaries.md, docs/paragraphs.md, docs/api.md
-->

This page explains the sentence splitter: the three functions, the shape of their output, and what a caller can rely on.

The rules that pick each split point are in [How a sentence boundary is decided](sentence-boundaries.md).

## The three functions

The three functions find the same sentences. They differ only in the shape of each item.

| Function | One item |
| --- | --- |
| `sentence_tokenize(input_string)` | the sentence |
| `char_indexed_sentence_tokenize(input_string)` | `(start, sentence)` |
| `span_indexed_sentence_tokenize(input_string)` | `(start, end, sentence)` |

```python
>>> from quebra_frases import sentence_tokenize, char_indexed_sentence_tokenize, span_indexed_sentence_tokenize
>>> text = "Mr. Smith bought cheapsite.com for 1.5 million dollars, i.e. he paid a lot for it. Did he mind? Adam Jones Jr. thinks he didn't. In any case, this isn't true... Well, with a probability of .9 it isn't."
>>> sentence_tokenize(text)
['Mr. Smith bought cheapsite.com for 1.5 million dollars, i.e. he paid a lot for it.', 'Did he mind?', "Adam Jones Jr. thinks he didn't.", "In any case, this isn't true...", "Well, with a probability of .9 it isn't."]
>>> char_indexed_sentence_tokenize(text)
[(0, 'Mr. Smith bought cheapsite.com for 1.5 million dollars, i.e. he paid a lot for it.'), (83, 'Did he mind?'), (96, "Adam Jones Jr. thinks he didn't."), (129, "In any case, this isn't true..."), (161, "Well, with a probability of .9 it isn't.")]
>>> span_indexed_sentence_tokenize(text)
[(0, 82, 'Mr. Smith bought cheapsite.com for 1.5 million dollars, i.e. he paid a lot for it.'), (83, 95, 'Did he mind?'), (96, 128, "Adam Jones Jr. thinks he didn't."), (129, 160, "In any case, this isn't true..."), (161, 201, "Well, with a probability of .9 it isn't.")]

```

## The whitespace between sentences

The splitter removes the whitespace run between two sentences. It can also remove the whitespace at the end of the text. The sentences keep all other characters. The spans give the true position of each sentence, also when more than one space separates them.

```python
>>> from quebra_frases import span_indexed_sentence_tokenize
>>> span_indexed_sentence_tokenize("One.  Two. Three.")
[(0, 4, 'One.'), (6, 10, 'Two.'), (11, 17, 'Three.')]

```

Chinese and Japanese write no space after a sentence. The splitter splits after their sentence marks without one, and a closing quote stays with its sentence.

```python
>>> from quebra_frases import sentence_tokenize
>>> sentence_tokenize("他说：“我来了。”她笑了。")
['他说：“我来了。”', '她笑了。']

```

Whitespace at the start of the text stays with the first sentence. Whitespace at the end of the text is dropped when it comes directly after a sentence mark that ends a sentence. In other cases it stays in the last sentence, for example after the abbreviation "etc.".

```python
>>> from quebra_frases import sentence_tokenize
>>> sentence_tokenize("Hi. ")
['Hi.']

```

An empty text gives a list with one empty string.

## What a caller can rely on

- The text between two sentences is always a whitespace run, or nothing for Chinese and Japanese. Each sentence is a slice of the input. `sentence_tokenize` builds the list this way, and `test_join_lossless` and `test_chinese_split_is_lossless` check it.
- In `span_indexed_sentence_tokenize`, `text[start:end]` always equals the sentence. The function builds each item from that slice, and `test_sentence_spans` checks it over generated texts.
- `char_indexed_sentence_tokenize` returns the start and the sentence of each `span_indexed_sentence_tokenize` item.

---

[← Prev](words.md) · [Home](index.md) · [Next →](sentence-boundaries.md)
