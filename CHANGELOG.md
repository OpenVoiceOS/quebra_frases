# Changelog

## [0.3.8a12](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a12) (2026-12-25)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a11...0.3.8a12)

**Merged pull requests:**

- docs: rewrite the README and add a docs folder [\#55](https://github.com/OpenVoiceOS/quebra_frases/pull/55) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- ci: publish the alpha when a fork pull request is merged [\#53](https://github.com/OpenVoiceOS/quebra_frases/pull/53) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.3.8a11](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a11) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a10...0.3.8a11)

**Closed issues:**

- flatten: a list nested 999 levels deep raises RecursionError [\#44](https://github.com/OpenVoiceOS/quebra_frases/issues/44)

**Merged pull requests:**

- flatten: walk nested lists with an explicit stack [\#48](https://github.com/OpenVoiceOS/quebra_frases/pull/48) ([Beehtrix](https://github.com/Beehtrix))

## [0.3.8a10](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a10) (2026-12-21)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a9...0.3.8a10)

**Closed issues:**

- chunk: an empty delimiter still splits the text into characters [\#45](https://github.com/OpenVoiceOS/quebra_frases/issues/45)

**Merged pull requests:**

- fix: ignore empty string delimiters in chunk [\#50](https://github.com/OpenVoiceOS/quebra_frases/pull/50) ([Eljees](https://github.com/Eljees))

## [0.3.8a9](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a9) (2026-11-25)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a8...0.3.8a9)

**Merged pull requests:**

- docs: complete pages, figures and navigation [\#46](https://github.com/OpenVoiceOS/quebra_frases/pull/46) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.3.8a8](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a8) (2026-11-24)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a7...0.3.8a8)

**Merged pull requests:**

- fix: tokenizer edge cases \(trailing space, one-character pieces, span offsets, flatten, chunk\) [\#41](https://github.com/OpenVoiceOS/quebra_frases/pull/41) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.3.8a7](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a7) (2026-11-24)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a6...0.3.8a7)

**Merged pull requests:**

- docs: README, docs index, navigation and agent hints [\#39](https://github.com/OpenVoiceOS/quebra_frases/pull/39) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.3.8a6](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a6) (2026-11-22)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a5...0.3.8a6)

**Merged pull requests:**

- fix: keep a spaced closing quote with its sentence [\#37](https://github.com/OpenVoiceOS/quebra_frases/pull/37) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.3.8a5](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a5) (2026-11-22)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a4...0.3.8a5)

**Merged pull requests:**

- fix: end a sentence after !, and after 。？！ with no space [\#35](https://github.com/OpenVoiceOS/quebra_frases/pull/35) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.3.8a4](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a4) (2026-11-21)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a3...0.3.8a4)

**Merged pull requests:**

- fix: end a sentence after a cited unit symbol that follows a number [\#33](https://github.com/OpenVoiceOS/quebra_frases/pull/33) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.3.8a3](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a3) (2026-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/0.3.8a2...0.3.8a3)

**Merged pull requests:**

- fix: an acronym in capitals before a period ends the sentence [\#31](https://github.com/OpenVoiceOS/quebra_frases/pull/31) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.3.8a2](https://github.com/OpenVoiceOS/quebra_frases/tree/0.3.8a2) (2026-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/V0.3.8a1...0.3.8a2)

**Merged pull requests:**

- ci: release through the shared gh-automations workflows [\#29](https://github.com/OpenVoiceOS/quebra_frases/pull/29) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: sentence\_tokenize ends a sentence after a Roman numeral with no vowel [\#28](https://github.com/OpenVoiceOS/quebra_frases/pull/28) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: sentence\_tokenize ends a sentence after a non-Latin word or another Latin vowel [\#27](https://github.com/OpenVoiceOS/quebra_frases/pull/27) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: sentence\_tokenize keeps an ordinal before a lowercase word in the sentence [\#26](https://github.com/OpenVoiceOS/quebra_frases/pull/26) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: word\_tokenize gives every character a token and ends a number on a digit [\#25](https://github.com/OpenVoiceOS/quebra_frases/pull/25) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: word\_tokenize keeps combining marks inside the word [\#24](https://github.com/OpenVoiceOS/quebra_frases/pull/24) ([goldyfruit](https://github.com/goldyfruit))
- test: word\_tokenize keeps a fraction and a signed number whole; CI runs pytest [\#21](https://github.com/OpenVoiceOS/quebra_frases/pull/21) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- ci\(renovate\): spell the base-branch key baseBranchPatterns [\#20](https://github.com/OpenVoiceOS/quebra_frases/pull/20) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- ci\(renovate\): open dependency updates against dev [\#19](https://github.com/OpenVoiceOS/quebra_frases/pull/19) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: delimiter escaping, leading separators, end-of-string spans, sentence offsets [\#18](https://github.com/OpenVoiceOS/quebra_frases/pull/18) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: build on Python 3.14 and repair the license check [\#17](https://github.com/OpenVoiceOS/quebra_frases/pull/17) ([JarbasAl](https://github.com/JarbasAl))
- fix: keep abbreviations and initials from ending a sentence [\#16](https://github.com/OpenVoiceOS/quebra_frases/pull/16) ([JarbasAl](https://github.com/JarbasAl))
- docs: add runnable examples [\#13](https://github.com/OpenVoiceOS/quebra_frases/pull/13) ([JarbasAl](https://github.com/JarbasAl))
- Update stefanzweifel/git-auto-commit-action action to v7 [\#11](https://github.com/OpenVoiceOS/quebra_frases/pull/11) ([renovate[bot]](https://github.com/apps/renovate))
- Update actions/setup-python action to v6 [\#10](https://github.com/OpenVoiceOS/quebra_frases/pull/10) ([renovate[bot]](https://github.com/apps/renovate))
- Update actions/checkout action to v6 [\#9](https://github.com/OpenVoiceOS/quebra_frases/pull/9) ([renovate[bot]](https://github.com/apps/renovate))
- Update dependency python to 3.14 [\#6](https://github.com/OpenVoiceOS/quebra_frases/pull/6) ([renovate[bot]](https://github.com/apps/renovate))

## [V0.3.8a1](https://github.com/OpenVoiceOS/quebra_frases/tree/V0.3.8a1) (2025-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/quebra_frases/compare/V0.3.7...V0.3.8a1)

**Merged pull requests:**

- Configure Renovate [\#5](https://github.com/OpenVoiceOS/quebra_frases/pull/5) ([renovate[bot]](https://github.com/apps/renovate))



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
