# Words

<!-- agent-hint
covers: what word_tokenize and its indexed forms return, what one token is, and what the tests guarantee
source: quebra_frases/tokenization.py:_WORD_REGEX, test/test_tokenization.py:TestWordTokenizeCoverage, test/test_tokenization.py:TestWordTokenizeNumbers, test/test_chunking.py:test_word
generated: no
verify: python3 docs/check_examples.py
see: docs/sentences.md, docs/whitespace.md, docs/api.md
-->

This page explains the word tokenizer: the three functions, what one token is, and what a caller can rely on.

## The three functions

The three functions find the same tokens. They differ only in the shape of each item.

| Function | One item |
| --- | --- |
| `word_tokenize(input_string)` | the token |
| `char_indexed_word_tokenize(input_string)` | `(start, token)` |
| `span_indexed_word_tokenize(input_string)` | `(start, end, token)` |

The end offset is exclusive, so `text[start:end]` gives the token back.

```python
>>> from quebra_frases import word_tokenize, char_indexed_word_tokenize, span_indexed_word_tokenize
>>> text = "sometimes i develop stuff for mycroft, mycroft is FOSS!"
>>> word_tokenize(text)
['sometimes', 'i', 'develop', 'stuff', 'for', 'mycroft', ',', 'mycroft', 'is', 'FOSS', '!']
>>> char_indexed_word_tokenize(text)
[(0, 'sometimes'), (10, 'i'), (12, 'develop'), (20, 'stuff'), (26, 'for'), (30, 'mycroft'), (37, ','), (39, 'mycroft'), (47, 'is'), (50, 'FOSS'), (54, '!')]
>>> span_indexed_word_tokenize(text)
[(0, 9, 'sometimes'), (10, 11, 'i'), (12, 19, 'develop'), (20, 25, 'stuff'), (26, 29, 'for'), (30, 37, 'mycroft'), (37, 38, ','), (39, 46, 'mycroft'), (47, 49, 'is'), (50, 54, 'FOSS'), (54, 55, '!')]

```

## What one token is

The tokenizer tries four patterns at each position, in this order. The first pattern that matches gives the token.

1. A number with a separator inside it. It has an optional minus sign, digits, and then one or more groups of a separator and digits. The separators are `,`, `.`, `:`, `/`, the Arabic decimal separator U+066B and the Arabic thousands separator U+066C. The number ends on a digit, so a separator at the end is a token of its own.
2. A dotted run such as "i.e.". It is one or more groups of a period and letters, and then a final period. Letters usually come before the first period. The pattern does not know abbreviations, so a name such as "site.com." at the end of a sentence is also one token, with its last period. A run can start with its period only directly after a word character, such as a letter, a digit or an underscore: "my-site.com." gives "my-site" and ".com.". After a space, ".NET." gives the three tokens ".", "NET" and ".".
3. A word. It is a run of letters, combining marks, number characters, ASCII apostrophes and hyphens. The zero-width non-joiner and the zero-width joiner (U+200C, U+200D) stay inside the word, because Persian and Indic words contain them.
4. Any other character that is not whitespace. A punctuation mark, a currency sign or a symbol is a token of its own.

The typographic apostrophe "’" (U+2019) is not in the set of pattern 3. It is a token of its own, so it cuts a word such as "don’t" into three tokens. The ASCII apostrophe stays in the word.

```python
>>> from quebra_frases import word_tokenize
>>> word_tokenize("14:30.")
['14:30', '.']
>>> word_tokenize("2 and (3/4)")
['2', 'and', '(', '3/4', ')']
>>> word_tokenize("-2.5")
['-2.5']
>>> word_tokenize("a&b @c 10°C")
['a', '&', 'b', '@', 'c', '10', '°', 'C']

```

Combining marks stay in the word. Devanagari, Thai and other scripts write vowel signs as combining marks. The joiner characters also stay in the word.

```python
>>> from quebra_frases import word_tokenize
>>> word_tokenize("बत्ती की चमक बढ़ाओ!")
['बत्ती', 'की', 'चमक', 'बढ़ाओ', '!']
>>> word_tokenize("می‌خواهم بروم")
['می\u200cخواهم', 'بروم']

```

Thai writes no space between words, and the tokenizer does not split a run of Thai letters.

```python
>>> from quebra_frases import word_tokenize
>>> word_tokenize("เพิ่มความสว่างไฟ!")
['เพิ่มความสว่างไฟ', '!']

```

## What a caller can rely on

The test `TestWordTokenizeCoverage` checks these properties over a set of sentences in many scripts. It also checks the first and the third property over every Unicode code point except the surrogates.

- Every character that is not whitespace is in exactly one token.
- No token holds a whitespace character.
- The spans come in text order and do not overlap, and `text[start:end]` equals the token.
- `word_tokenize` and `char_indexed_word_tokenize` return the same tokens as `span_indexed_word_tokenize`.

---

[← Prev](getting-started.md) · [Home](index.md) · [Next →](sentences.md)
