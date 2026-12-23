import pytest


@pytest.mark.parametrize("args, expected", [
    ((['flower', 'flow', 'flight'],), 'fl'),
    ((['dog', 'car'],), ''),
    ((['same', 'same'],), 'same'),
    ((['a'],), 'a'),
    ((['', 'b'],), ''),
])
def test_longest_common_prefix(args, expected):
    from longest_common_prefix import longest_common_prefix

    assert longest_common_prefix(*args) == expected


def test_trie():
    from trie import Trie

    trie = Trie()
    assert not trie.search("car")
    for word in ("car", "card", "dog"):
        trie.insert(word)
    assert [trie.search(w) for w in ("car", "card", "ca", "cars", "dog")] == [
        True, True, False, False, True,
    ]
    assert [trie.starts_with(p) for p in ("ca", "card", "cards", "d", "x")] == [
        True, True, False, True, False,
    ]


@pytest.mark.parametrize("args, expected", [
    ((['cat', 'bat', 'rat'], 'the cattle was rattled by the battery'), 'the cat was rat by the bat'),
    ((['a', 'aa'], 'aab b'), 'a b'),
    ((['x'], 'no match'), 'no match'),
    ((['cat'], 'cats catalog ca'), 'cat cat ca'),
])
def test_replace_words(args, expected):
    from replace_words import replace_words

    assert replace_words(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((['mobile', 'mouse', 'moneypot', 'monitor', 'mousepad'], 'mouse'), [['mobile', 'moneypot', 'monitor'], ['mobile', 'moneypot', 'monitor'], ['mouse', 'mousepad'], ['mouse', 'mousepad'], ['mouse', 'mousepad']]),
    ((['havana'], 'hat'), [['havana'], ['havana'], []]),
    ((['b', 'a'], 'a'), [['a']]),
])
def test_suggested_products(args, expected):
    from suggested_products import suggested_products

    assert suggested_products(*args) == expected
