import pytest


@pytest.mark.parametrize("args, expected", [
    (('python',), 'nohtyp'),
    (('',), ''),
    (('a b',), 'b a'),
])
def test_reverse_string(args, expected):
    from string_basics import reverse_string

    assert reverse_string(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('interview',), 4),
    (('gym',), 0),
    (('AEiou',), 5),
])
def test_count_vowels(args, expected):
    from string_basics import count_vowels

    assert count_vowels(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('python',), 5),
    (('interview',), 5),
    (('a1 b2!',), 1),
    (('',), 0),
])
def test_count_consonants(args, expected):
    from string_basics import count_consonants

    assert count_consonants(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('interview',), '*nt*rv**w'),
    (('GYM',), 'GYM'),
    (('Apple',), '*ppl*'),
])
def test_mask_vowels(args, expected):
    from string_basics import mask_vowels

    assert mask_vowels(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('data engineer',), 'dataengineer'),
    (('a  b\tc\n',), 'abc'),
    (('   ',), ''),
])
def test_remove_spaces(args, expected):
    from string_basics import remove_spaces

    assert remove_spaces(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('data@123#engineer!',), 'data123engineer'),
    (('@#$',), ''),
])
def test_keep_alphanumeric(args, expected):
    from string_basics import keep_alphanumeric

    assert keep_alphanumeric(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('data engineering',), 'Data Engineering'),
    (('HELLO world',), 'Hello World'),
    (('',), ''),
    (("it's fine",), "It's Fine"),
])
def test_title_case(args, expected):
    from string_basics import title_case

    assert title_case(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('programming',), 'progamin'),
    (('aaaa',), 'a'),
    (('aA',), 'aA'),
])
def test_remove_duplicate_chars(args, expected):
    from string_basics import remove_duplicate_chars

    assert remove_duplicate_chars(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('aaabbc',), 'a3b2c1'),
    (('abc',), 'a1b1c1'),
    (('',), ''),
    (('aabaa',), 'a2b1a2'),
])
def test_run_length_encode(args, expected):
    from string_basics import run_length_encode

    assert run_length_encode(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('  hello   world  ',), 2),
    (('   ',), 0),
    (('one',), 1),
])
def test_count_words(args, expected):
    from word_problems import count_words

    assert count_words(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('python coding interview',), 9),
    (('',), 0),
])
def test_longest_word_length(args, expected):
    from word_problems import longest_word_length

    assert longest_word_length(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('data engineering interview',), 'interview engineering data'),
    (('  a  b ',), 'b a'),
    (('',), ''),
])
def test_reverse_words(args, expected):
    from word_problems import reverse_words

    assert reverse_words(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('A man, a plan, a canal: Panama',), True),
    (('python',), False),
    (('',), True),
    (('0P',), False),
    (('abca',), False),
    (('a..b a',), True),
    (('ab,,b.a',), True),
    (('abcda',), False),
    (('ab!',), False),
])
def test_is_palindrome(args, expected):
    from string_comparison import is_palindrome

    assert is_palindrome(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('apple', 'pear'), {'p', 'a', 'e'}),
    (('abc', 'xyz'), set()),
    (('', 'a'), set()),
])
def test_common_characters(args, expected):
    from string_comparison import common_characters

    assert common_characters(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('abcd', 'cdab'), True),
    (('abcd', 'abdc'), False),
    (('', ''), True),
    (('aa', 'a'), False),
])
def test_is_rotation(args, expected):
    from string_comparison import is_rotation

    assert is_rotation(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('11', '123'), '134'),
    (('999', '1'), '1000'),
    (('0', '0'), '0'),
    (('100', '1'), '101'),
    (('1', '100'), '101'),
    (('45', '54'), '99'),
])
def test_add_strings(args, expected):
    from string_parsing import add_strings

    assert add_strings(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('   -42',), -42),
    (('4193 words',), 4193),
    (('words 7',), 0),
    (('',), 0),
    (('+-12',), 0),
    (('-91283472332',), -2147483648),
    (('2147483648',), 2147483647),
])
def test_string_to_integer(args, expected):
    from string_parsing import string_to_integer

    assert string_to_integer(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('MCMXCIV',), 1994),
    (('III',), 3),
    (('LVIII',), 58),
    (('DCXXI',), 621),
    (('CDXLIV',), 444),
])
def test_roman_to_integer(args, expected):
    from string_parsing import roman_to_integer

    assert roman_to_integer(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('AB',), 28),
    (('A',), 1),
    (('ZY',), 701),
])
def test_excel_column_number(args, expected):
    from string_parsing import excel_column_number

    assert excel_column_number(*args) == expected
