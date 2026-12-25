# quebra_frases

<!-- agent-hint
covers: what quebra_frases does, how to install it, and one example of each main kind of split
source: quebra_frases/tokenization.py, quebra_frases/chunks.py, quebra_frases/tokens.py, pyproject.toml, test/
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md, AGENTS.md
-->

quebra_frases is a Python library that splits text into words, sentences, paragraphs and chunks. The word, sentence, paragraph and whitespace splitters also return the character offsets of each piece. The sentence splitter knows abbreviations, initials, unit symbols and ordinals. It also splits Chinese and Japanese text, which puts no space between sentences.

## Install

```bash
uv pip install --prerelease=allow quebra_frases
```

Use `--prerelease=allow`, because release 0.3.7 does not have the word and sentence rules that these pages describe. The only dependency is `regex`.

## Example

```python
>>> from quebra_frases import word_tokenize, sentence_tokenize, chunk
>>> word_tokenize("on 11/11/2023 at 13:00")
['on', '11/11/2023', 'at', '13:00']
>>> sentence_tokenize("D. Afonso reinou de 1139 a 1185. Sr. Silva chegou às 16:30.")
['D. Afonso reinou de 1139 a 1185.', 'Sr. Silva chegou às 16:30.']
>>> chunk("sometimes i develop stuff for mycroft, mycroft is FOSS!", ["mycroft"])
['sometimes i develop stuff for', 'mycroft', ',', 'mycroft', 'is FOSS!']

```

## Documentation

| Page | What you get there |
| --- | --- |
| [Getting started](docs/getting-started.md) | One run of each kind of split, step by step |
| [Words](docs/words.md) | What one word token is |
| [Sentences](docs/sentences.md) | The sentence functions and their output |
| [How a sentence boundary is decided](docs/sentence-boundaries.md) | The rules, the lists, their sources and the limits |
| [Paragraphs](docs/paragraphs.md) | The split at blank lines |
| [Whitespace](docs/whitespace.md) | The split at whitespace runs |
| [Chunks](docs/chunks.md) | The cut at your own delimiters |
| [Comparing samples](docs/comparing-samples.md) | The words that sample sentences share or do not share |
| [Empty text, wrong types and long text](docs/inputs.md) | The results for input at the edges |
| [Performance](docs/performance.md) | Measured times by text length |
| [API reference](docs/api.md) | Every public function and its signature |
| [quebra_frases in the OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/quebra-frases/) | The library as one part of OpenVoiceOS |

The `examples/` folder holds five scripts: word tokens, sentences and paragraphs, whitespace spans, chunking, and sample comparison.

## License

Apache-2.0. See [LICENSE](LICENSE).
