# 🆕 Trie (Prefix Tree)

**For data engineering: low.** Used for autocomplete and for finding the longest matching prefix.

**Spot it:** many words, and many questions about how words *begin*.

**Idea:** a tree of letters. Words with the same beginning share the same path. Each node needs two things: its children (a dict from letter to node) and a flag "a word ends here".

Example: "car", "cat" and "dog" need 7 nodes below the root instead of 9 letters, because "ca" is stored once.

**Cost:** O(length of the word) for each operation, no matter how many words are stored.

**Watch out:** "this path exists" and "a word ends here" are different things. After adding "car", the word "ca" is not in the trie, but the prefix "ca" is.

**Simpler alternative:** a sorted list and `bisect` also find all words with a given prefix. Mention both, then choose.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Longest Common Prefix](longest_common_prefix.py) | `longest_common_prefix` | [LeetCode 14](https://leetcode.com/problems/longest-common-prefix/) Easy |
| [Implement a Trie](trie.py) | `Trie` | [LeetCode 208](https://leetcode.com/problems/implement-trie-prefix-tree/) Medium |
| [Replace Words](replace_words.py) | `replace_words` | [LeetCode 648](https://leetcode.com/problems/replace-words/) Medium |
| [Search Suggestions](suggested_products.py) | `suggested_products` | [LeetCode 1268](https://leetcode.com/problems/search-suggestions-system/) Medium |

Check your work from the repo root:

```bash
uv run pytest topics/36_trie
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>longest_common_prefix</code></summary>No trie needed yet: compare the letters position by position. zip(*words) helps.</details>
<details><summary><code>Trie</code></summary>Write one helper that walks along a word and returns the last node, or None. Both searches use it.</details>
<details><summary><code>replace_words</code></summary>Walk down the trie and stop at the first node where a root ends.</details>
<details><summary><code>suggested_products</code></summary>Sort the products. All words with the same prefix are then neighbours, and bisect finds the first.</details>
