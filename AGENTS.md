# AGENTS.md

quebra_frases splits text into words, sentences, paragraphs and chunks, with the character offsets of each piece. It is a pure Python library with one dependency, `regex`.

## Map

| Path | What it holds |
| --- | --- |
| `quebra_frases/tokenization.py` | The word, sentence, paragraph and whitespace splitters. The abbreviation, unit and vowel lists, with the sources of the unit and vowel lists. |
| `quebra_frases/chunks.py` | `chunk`, `chunk_list`, `find_spans` and the `get_*_chunks` functions |
| `quebra_frases/tokens.py` | The `get_*_tokens` functions |
| `quebra_frases/list_utils.py` | `flatten` |
| `quebra_frases/version.py` | The version. The release process rewrites the version block. |
| `test/` | The test suite |
| `examples/` | Five scripts that run each kind of split |
| `scripts/docs_figures.py` | Writes the SVG figure in `docs/figures/`, and with `--measure` the timings that it draws |
| `docs/` | The user documentation. `docs/index.md` gives the reading order. |
| `docs/check_examples.py` | Compares the README and `docs/` with the source and the tests |
| `readme.md` | The README. `pyproject.toml` names it in lower case. |

## Setup and test

```bash
uv venv .venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/python -m pytest test
```

`.github/workflows/build_tests.yml` runs the tests in `test/` with the `test` extra, on the Python versions that the file lists. `.github/workflows/license_check.yml` checks the licenses of the dependencies. The repository has no lint workflow.

A merged pull request into `dev` publishes an alpha (`release_workflow.yml`), except when it changes only documentation pages and images. A push to `master` publishes a stable release (`publish_stable.yml`).

## Rules the tests enforce

- Every character that is not whitespace is in exactly one word token (`TestWordTokenizeCoverage`, over every code point except the surrogates).
- The span functions return slices of the input, in order, with only whitespace between them (`test/test_span_invariants.py`).
- `sentence_tokenize` removes only whitespace, between sentences or after the last one (`test_join_lossless`, `test_chinese_split_is_lossless`, `test_sentence_spans`).
- A `chunk` delimiter is a literal string, not a pattern (`TestReportedDefects`).
- `flatten` raises `ValueError` on a list that contains itself (`test_flatten_rejects_cycles`).
- The letters in `_VOWELS` do not include the consonant letters that have a vowel name (`test_consonant_letters_with_vowel_names_are_not_vowels`).

## Docs

- Run `python3 docs/check_examples.py` after a change to the code, the tests or the docs. It needs no install. No workflow runs it.
- Each `>>>` example in the README and `docs/` must repeat a call and a result that a test asserts. To add an example, add the test first.
- [docs/sentence-boundaries.md](docs/sentence-boundaries.md) repeats the abbreviation and unit lists of `tokenization.py`. Change the page together with the code.
- Do not edit the version block in `quebra_frases/version.py` by hand.
