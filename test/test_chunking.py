import unittest

import pytest

from quebra_frases import *


class TestChunking(unittest.TestCase):

    def test_word(self):
        self.assertEqual(
            word_tokenize(
                "sometimes i develop stuff for mycroft, mycroft is FOSS!", ),
            ['sometimes', 'i', 'develop', 'stuff', 'for', 'mycroft', ',',
             'mycroft', 'is', 'FOSS', '!'])
        self.assertEqual(
            word_tokenize("100%"),
            ['100', '%'])
        # A digit run joined by "/" is one token, the same as "1.5" and
        # "13:00": the numeric alternative of _WORD_REGEX takes [,.:/] as
        # in-number separators since #1, so a fraction or a date reaches a
        # number parser whole ("3/4", "11/11/2023"). A "/" between spaces
        # or between letters is still its own token.
        self.assertEqual(
            word_tokenize("2 and 3/4"),
            ['2', 'and', '3/4'])
        self.assertEqual(
            word_tokenize("2 and (3/4)"),
            ['2', 'and', '(', '3/4', ')'])
        self.assertEqual(
            word_tokenize("2 and [3/4]"),
            ['2', 'and', '[', '3/4', ']'])
        self.assertEqual(
            word_tokenize("on 11/11/2023 at 13:00"),
            ['on', '11/11/2023', 'at', '13:00'])
        self.assertEqual(
            word_tokenize("3 / 4 and a/b"),
            ['3', '/', '4', 'and', 'a', '/', 'b'])
        self.assertEqual(
            word_tokenize("2 and 3\\4"),
            ['2', 'and', '3', "\\", '4'])

        self.assertEqual(
            char_indexed_word_tokenize(
                "sometimes i develop stuff for mycroft, mycroft is FOSS!", ),
            [(0, 'sometimes'), (10, 'i'), (12, 'develop'), (20, 'stuff'),
             (26, 'for'), (30, 'mycroft'), (37, ','), (39, 'mycroft'),
             (47, 'is'), (50, 'FOSS'), (54, '!')])

        self.assertEqual(
            span_indexed_word_tokenize("sometimes i develop stuff for "
                                       "mycroft, mycroft is FOSS!", ),
            [(0, 9, 'sometimes'), (10, 11, 'i'), (12, 19, 'develop'),
             (20, 25, 'stuff'), (26, 29, 'for'), (30, 37, 'mycroft'),
             (37, 38, ','), (39, 46, 'mycroft'), (47, 49, 'is'),
             (50, 54, 'FOSS'), (54, 55, '!')])

        # A leading "-" on a digit run is the sign of a negative number
        # since #3 ("-2", "-2.5"); a "-" set apart by a space is an operator
        self.assertEqual(
            word_tokenize("-2"),
            ['-2'])
        self.assertEqual(
            word_tokenize("-2.5"),
            ['-2.5'])
        self.assertEqual(
            word_tokenize("- 2"),
            ['-', '2'])
        self.assertEqual(
            word_tokenize("2 - 2"),
            ['2', '-', '2'])

    def test_word_combining_marks(self):
        # Vowel signs, viramas and tone marks (Unicode category Mn/Mc) are
        # part of the word they sit on. Thai writes no spaces between words,
        # so the whole run is one token; punctuation is still split off.
        self.assertEqual(
            word_tokenize("เพิ่มความสว่างไฟ"),
            ['เพิ่มความสว่างไฟ'])
        self.assertEqual(
            word_tokenize("เพิ่มความสว่างไฟ!"),
            ['เพิ่มความสว่างไฟ', '!'])
        self.assertEqual(
            word_tokenize("ปิดไฟ, เปิดเพลง?"),
            ['ปิดไฟ', ',', 'เปิดเพลง', '?'])
        # Hindi (Devanagari)
        self.assertEqual(
            word_tokenize("नमस्ते"),
            ['नमस्ते'])
        self.assertEqual(
            word_tokenize("बत्ती की चमक बढ़ाओ!"),
            ['बत्ती', 'की', 'चमक', 'बढ़ाओ', '!'])
        # Bengali
        self.assertEqual(
            word_tokenize("আলো বাড়াও"),
            ['আলো', 'বাড়াও'])
        # Tamil
        self.assertEqual(
            word_tokenize("விளக்கை அணை"),
            ['விளக்கை', 'அணை'])
        # a Latin accent written as a separate combining mark (NFD) stays
        # on its letter too
        self.assertEqual(
            word_tokenize("cafe\u0301 noir"),
            ['cafe\u0301', 'noir'])
        # spans still cover the whole word, marks included
        self.assertEqual(
            span_indexed_word_tokenize("नमस्ते दुनिया"),
            [(0, 6, 'नमस्ते'), (7, 13, 'दुनिया')])

    def test_empty(self):
        test_sent = "this is a   string with  many \t spaces and \n\r\t\r stuff"
        self.assertEqual(
            get_empty_spans(test_sent),
            [(4, 5, ' '),
             (7, 8, ' '),
             (9, 12, '   '),
             (18, 19, ' '),
             (23, 25, '  '),
             (29, 32, ' \t '),
             (38, 39, ' '),
             (42, 48, ' \n\r\t\r ')]
        )
        self.assertEqual(
            span_indexed_empty_space_tokenize(test_sent),
            [(0, 4, 'this'),
             (5, 7, 'is'),
             (8, 9, 'a'),
             (12, 18, 'string'),
             (19, 23, 'with'),
             (25, 29, 'many'),
             (32, 38, 'spaces'),
             (39, 42, 'and'),
             (48, 53, 'stuff')]
        )
        self.assertEqual(
            char_indexed_empty_space_tokenize(test_sent),
            [(0, 'this'),
             (5, 'is'),
             (8, 'a'),
             (12, 'string'),
             (19, 'with'),
             (25, 'many'),
             (32, 'spaces'),
             (39, 'and'),
             (48, 'stuff')]
        )
        self.assertEqual(
            empty_space_tokenize(test_sent),
            ['this', 'is', 'a', 'string',
             'with', 'many', 'spaces', 'and', 'stuff']
        )

    def test_sentence(self):
        test_sent = "Mr. Smith bought cheapsite.com for 1.5 million " \
                    "dollars, i.e. he paid a lot for it. Did he mind? Adam " \
                    "Jones Jr. thinks he didn't. In any case, this isn't true..." \
                    " Well, with a probability of .9 it isn't."
        self.assertEqual(
            sentence_tokenize(test_sent),
            [
                'Mr. Smith bought cheapsite.com for 1.5 million dollars, i.e. he paid a lot for it.',
                'Did he mind?',
                "Adam Jones Jr. thinks he didn't.",
                "In any case, this isn't true...",
                "Well, with a probability of .9 it isn't."
            ]
        )
        self.assertEqual(
            char_indexed_sentence_tokenize(test_sent),
            [(0, 'Mr. Smith bought cheapsite.com for 1.5 million dollars, '
                 'i.e. he paid a lot for it.'),
             (83, 'Did he mind?'),
             (96, "Adam Jones Jr. thinks he didn't."),
             (129, "In any case, this isn't true..."),
             (161, "Well, with a probability of .9 it isn't.")]
        )
        self.assertEqual(
            span_indexed_sentence_tokenize(test_sent),
            [(0, 82, 'Mr. Smith bought cheapsite.com for 1.5 million '
                     'dollars, i.e. he paid a lot for it.'),
             (83, 95, 'Did he mind?'),
             (96, 128, "Adam Jones Jr. thinks he didn't."),
             (129, 160, "In any case, this isn't true..."),
             (161, 201, "Well, with a probability of .9 it isn't.")]
        )

    def test_paragraph(self):
        test_str = 'This is a paragraph!\n\t\nThis is another ' \
                   'one.\t\n\tUsing multiple lines\t   \n     ' \
                   '\n\tparagraph 3 says goodbye'
        self.assertEqual(
            paragraph_tokenize(test_str),
            ['This is a paragraph!\n\t\n',
             'This is another one.\t\n\tUsing multiple lines\t   \n     \n',
             '\tparagraph 3 says goodbye'])
        self.assertEqual(
            char_indexed_paragraph_tokenize(test_str),
            [(0, 'This is a paragraph!\n\t\n'),
             (23,
              'This is another one.\t\n\tUsing multiple lines\t   \n     \n'),
             (77, '\tparagraph 3 says goodbye')])
        self.assertEqual(
            span_indexed_paragraph_tokenize(test_str),
            [(0, 23, 'This is a paragraph!\n\t\n'),
             (23, 77,
              'This is another one.\t\n\tUsing multiple lines\t   \n     \n'),
             (77, 102, '\tparagraph 3 says goodbye')])

    def test_chunk(self):
        self.assertEqual(
            chunk("sometimes i develop stuff for mycroft, mycroft is FOSS!",
                  delimiters=["mycroft"]),
            ['sometimes i develop stuff for', 'mycroft', ',', 'mycroft',
             'is FOSS!']
        )
        self.assertEqual(
            chunk_list(['A', 'WORD', 'B', 'C', 'WORD', 'D'],
                       delimiters=['WORD']),
            [['A'], ['B', 'C'], ['D']]
        )

    def test_get_tokens(self):
        samples = ["what do you dream about",
                   "what did you dream about",
                   "what are your dreams about",
                   "what were your dreams about"]
        self.assertEqual(
            get_common_tokens(samples),
            {'what', 'about'})
        self.assertEqual(
            get_uncommon_tokens(samples),
            {'do', 'were', 'your', 'you', 'dream', 'dreams', 'did', 'are'})
        self.assertEqual(
            get_exclusive_tokens(samples),
            {'do', 'did', 'are', 'were'})

        self.assertEqual(
            get_common_tokens(samples, squash=False),
            [['what', 'about'], ['what', 'about'],
             ['what', 'about'], ['what', 'about']])
        self.assertEqual(
            get_uncommon_tokens(samples, squash=False),
            [['do', 'you', 'dream'],
             ['did', 'you', 'dream'],
             ['are', 'your', 'dreams'],
             ['were', 'your', 'dreams']])
        self.assertEqual(
            get_exclusive_tokens(samples, squash=False),
            [['do'], ['did'], ['are'], ['were']])

    def test_get_chunks(self):
        samples = ["tell me what do you dream about",
                   "tell me what did you dream about",
                   "tell me what are your dreams about",
                   "tell me what were your dreams about"]
        self.assertEqual(get_common_chunks(samples),
                         {'tell me what', 'about'})

        self.assertEqual(
            get_common_chunks(samples, squash=False),
            [['tell me what', 'about'],
             ['tell me what', 'about'],
             ['tell me what', 'about'],
             ['tell me what', 'about']])

        self.assertEqual(get_uncommon_chunks(samples),
                         {'do you dream', 'did you dream',
                          'are your dreams', 'were your dreams'})

        self.assertEqual(get_uncommon_chunks(samples, squash=False),
                         [['do you dream'],
                          ['did you dream'],
                          ['are your dreams'],
                          ['were your dreams']])

        self.assertEqual(get_exclusive_chunks(samples),
                         {'do', 'did', 'are', 'were'})

        samples = ["what is the speed of light",
                   "what is the maximum speed of a firetruck",
                   "why are fire trucks red"]
        self.assertEqual(
            get_exclusive_chunks(samples),
            {'light', 'maximum', 'a firetruck', 'why are fire trucks red'})
        self.assertEqual(
            get_exclusive_chunks(samples, squash=False),
            [['light'],
             ['maximum', 'a firetruck'],
             ['why are fire trucks red']])

    def test_utils(self):
        self.assertEqual(
            flatten([["A", "B"], ["C"]]), ["A", "B", "C"]
        )
        self.assertEqual(
            flatten([("A", "B")]), ["A", "B"]
        )
        self.assertEqual(
            flatten([("A", "B"), ["C"], [["D", ["E", ["F"]]]]]),
            ["A", "B", "C", "D", "E", "F"]
        )


class TestReportedDefects(unittest.TestCase):
    """Inputs that were wrong on dev at c8e1e10, each the exact reported case."""

    def test_chunk_delimiter_is_a_literal(self):
        # "." read as a regex matched every character
        self.assertEqual(chunk("a.b|c", ["."]), ["a", ".", "b|c"])

    def test_chunk_delimiter_that_cannot_compile_alone(self):
        # "+" and "(" raised re.error straight out of the delimiter list
        self.assertEqual(chunk("a+b", ["+"]), ["a", "+", "b"])
        self.assertEqual(chunk("a(b", ["("]), ["a", "(", "b"])

    def test_paragraph_tokenize_leading_separator(self):
        # a leading newline indexed paragraphs[-1] on an empty list
        self.assertEqual(paragraph_tokenize("\nfirst"), ["first"])
        self.assertEqual(paragraph_tokenize("\nfirst\n\nsecond"),
                         ["first\n\n", "second"])

    def test_flatten_handles_deep_nesting(self):
        # 999 levels overwrote the interpreter's recursion limit
        nested = ["a"]
        for _ in range(5000):
            nested = [nested]
        self.assertEqual(flatten(nested), ["a"])

    def test_empty_span_at_end_of_string_keeps_its_length(self):
        # the trailing run of two spaces was reported as one character
        self.assertEqual(get_empty_spans("hello  world  "),
                         [(5, 7, "  "), (12, 14, "  ")])

    def test_empty_span_starting_at_index_zero(self):
        # `elif start:` is false when the run starts at 0, so it was dropped
        self.assertEqual(get_empty_spans("  a"), [(0, 2, "  ")])

    def test_sentence_spans_survive_a_double_space(self):
        # the offsets assumed exactly one space between sentences
        self.assertEqual(
            span_indexed_sentence_tokenize("One.  Two. Three."),
            [(0, 4, "One."), (6, 10, "Two."), (11, 17, "Three.")])


class TestTokenizerEdges(unittest.TestCase):
    """Inputs at the edges of a text: a trailing space, a one-character
    piece, leading blank lines, a string beside a list, no delimiters."""

    def test_trailing_space_is_not_a_sentence(self):
        # the text holds one sentence, with or without the space after it
        self.assertEqual(sentence_tokenize("Hi. "), ["Hi."])
        self.assertEqual(sentence_tokenize("Hi. "), sentence_tokenize("Hi."))
        self.assertEqual(span_indexed_sentence_tokenize("Hi. "),
                         [(0, 3, "Hi.")])

    def test_paragraph_spans_after_leading_blank_lines(self):
        text = "\n\nfoo\n\nbar"
        spans = span_indexed_paragraph_tokenize(text)
        self.assertEqual([piece for _, _, piece in spans],
                         paragraph_tokenize(text))
        for start, end, piece in spans:
            self.assertEqual(text[start:end], piece)
        self.assertEqual(spans, [(2, 7, "foo\n\n"), (7, 10, "bar")])
        self.assertEqual(char_indexed_paragraph_tokenize(text),
                         [(2, "foo\n\n"), (7, "bar")])

    def test_empty_space_tokenize_keeps_one_character_pieces(self):
        # str.split() with no argument splits on the same str.isspace()
        for text in ["a b", "a", "ab c", " a "]:
            self.assertEqual(empty_space_tokenize(text), text.split())
        self.assertEqual(empty_space_tokenize("a b"), ["a", "b"])
        self.assertEqual(empty_space_tokenize("a"), ["a"])

    def test_empty_space_span_ends_before_trailing_space(self):
        text = "ab "
        self.assertEqual(span_indexed_empty_space_tokenize(text),
                         [(0, 2, "ab")])
        self.assertEqual(text[0:2], "ab")
        self.assertEqual(char_indexed_empty_space_tokenize(text), [(0, "ab")])

    def test_flatten_rejects_cycles(self):
        items = []
        items.append(items)
        with self.assertRaises(ValueError):
            flatten(items)

        shared = ["a"]
        self.assertEqual(flatten([shared, shared]), ["a", "a"])

    def test_flatten_keeps_a_string_beside_a_list(self):
        self.assertEqual(flatten(["ab", ["c"]]), ["ab", "c"])
        self.assertEqual(flatten(["ab", ("c", ["d"])]), ["ab", "c", "d"])

    @pytest.mark.xfail(strict=True, raises=AssertionError, reason="quebra_frases#43")
    def test_flatten_keeps_a_string_argument_whole(self):
        # a string is one item at every level, the argument itself included
        self.assertEqual(flatten("abc"), ["abc"])
        self.assertEqual(flatten("abc", tuples=False), ["abc"])
        self.assertEqual(flatten(""), [""])

    def test_chunk_with_no_delimiters_is_the_whole_text(self):
        self.assertEqual(chunk("ab", []), ["ab"])
        self.assertEqual(chunk("ab", [], strip=False), ["ab"])

    def test_chunk_ignores_empty_delimiters(self):
        self.assertEqual(chunk("ab", ("",)), ["ab"])
        self.assertEqual(chunk(" ab ", ("", ""), strip=False), [" ab "])
        self.assertEqual(chunk("ab+cd", ("", "+", "")), ["ab", "+", "cd"])
        self.assertEqual(chunk("+ab+", iter(["", "+"]), strip=False),
                         ["", "+", "ab", "+", ""])
