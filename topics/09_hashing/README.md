# Hashing & Prefix Sums

**Spot it:** "count", "duplicate", "group", "pair that adds up to", "subarray that sums to".

**Idea:** remember what you have already seen, so each new item is answered with one O(1) lookup instead of another loop.

| You need to know | Store |
|---|---|
| Have I seen it? | `set` |
| Where / what goes with it? | `dict` value -> index |
| How many? | `Counter` |
| Which belong together? | `defaultdict(list)` with a shared key |

**Prefix sums:** the sum of `nums[i:j]` is `prefix[j] - prefix[i]`. So "a subarray ending here sums to k" means "I have seen the prefix `current - k` before".

**Watch out:** check the dict *before* storing the current item, or it may pair with itself.

More on prefix sums: [topic 23](../23_prefix_sums/).

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Two Sum](two_sum.py) | `two_sum` | [LeetCode 1](https://leetcode.com/problems/two-sum/) Easy | Google, Amazon, Meta, Microsoft, Goldman Sachs |
| [Pairs With Given Sum](pairs_with_sum.py) | `pairs_with_sum` | [LeetCode 1679](https://leetcode.com/problems/max-number-of-k-sum-pairs/) Medium, similar | - |
| [Contains Duplicate](contains_duplicate.py) | `contains_duplicate` | [LeetCode 217](https://leetcode.com/problems/contains-duplicate/) Easy | Microsoft |
| [Valid Anagram](is_anagram.py) | `is_anagram` | [LeetCode 242](https://leetcode.com/problems/valid-anagram/) Easy | Amazon, Meta |
| [Group Anagrams](group_anagrams.py) | `group_anagrams` | [LeetCode 49](https://leetcode.com/problems/group-anagrams/) Medium | Google, Amazon, Meta, Microsoft, Flipkart, Goldman Sachs |
| [Longest Consecutive Sequence](longest_consecutive.py) | `longest_consecutive` | [LeetCode 128](https://leetcode.com/problems/longest-consecutive-sequence/) Medium | Google, Amazon, Meta, Microsoft, Uber |
| [Subarray Sum Equals K](subarray_sum.py) | `subarray_sum` | [LeetCode 560](https://leetcode.com/problems/subarray-sum-equals-k/) Medium | Google, Amazon, Meta, Uber |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/09_hashing
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>two_sum</code></summary>For each number, which value would complete the pair? Have you seen it?</details>
<details><summary><code>pairs_with_sum</code></summary>One set for numbers seen, another for pairs found.</details>
<details><summary><code>contains_duplicate</code></summary>A set, and return the moment you meet a repeat.</details>
<details><summary><code>is_anagram</code></summary>Compare counts. Can you do it with a single dict: add for a, subtract for b?</details>
<details><summary><code>group_anagrams</code></summary>What dict key would be identical for all anagrams of a word?</details>
<details><summary><code>longest_consecutive</code></summary>Only start counting at x when x - 1 is absent.</details>
<details><summary><code>subarray_sum</code></summary>Count prefix sums in a dict that starts as {0: 1}. Why is that first entry needed?</details>
