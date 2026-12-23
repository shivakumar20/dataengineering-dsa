# Sliding Window

**Spot it:** *contiguous* subarray or substring, plus longest / shortest / maximum / "of size k" / "in the last 5 minutes".

**Fixed size:** add the item entering, subtract the item leaving.

**Variable size**
```text
for right in ...:
    add item[right] to the window
    while window is invalid:        # for "shortest", loop while it IS valid
        remove item[left]; left += 1
    update the answer
```

**Why O(n):** `left` never moves back, so each item enters once and leaves once.

**"Exactly k"** does not fit a window, but "at most k" does. So count `at_most(k) - at_most(k - 1)`.

**Watch out:** the size is `right - left + 1`. Shrinking on a sum only works when all numbers are positive; with negatives, use prefix sums.

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Maximum Sum of Size K](max_sum_subarray.py) | `max_sum_subarray` | [GFG](https://www.geeksforgeeks.org/problems/max-sum-subarray-of-size-k5313/1) Easy · [LeetCode 643](https://leetcode.com/problems/maximum-average-subarray-i/) Easy, similar | - |
| [Longest Substring Without Repeats](longest_unique_substring.py) | `longest_unique_substring` | [LeetCode 3](https://leetcode.com/problems/longest-substring-without-repeating-characters/) Medium | Google, Flipkart |
| [Minimum Size Subarray Sum](min_subarray_len.py) | `min_subarray_len` | [LeetCode 209](https://leetcode.com/problems/minimum-size-subarray-sum/) Medium | Amazon |
| [Longest Repeating Character Replacement](character_replacement.py) | `character_replacement` | [LeetCode 424](https://leetcode.com/problems/longest-repeating-character-replacement/) Medium | - |
| 🆕 [Find All Anagrams in a String](find_anagrams.py) | `find_anagrams` | [LeetCode 438](https://leetcode.com/problems/find-all-anagrams-in-a-string/) Medium | - |
| 🆕 [Longest Substring With K Distinct](longest_k_distinct.py) | `longest_k_distinct` | [LeetCode 904](https://leetcode.com/problems/fruit-into-baskets/) Medium, similar · [LeetCode 340](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/) Medium 🔒 | - |
| 🆕 [Subarrays With Exactly K Distinct](subarrays_with_k_distinct.py) | `subarrays_with_k_distinct` | [LeetCode 992](https://leetcode.com/problems/subarrays-with-k-different-integers/) Hard | - |
| [Minimum Window Substring](min_window.py) | `min_window` | [LeetCode 76](https://leetcode.com/problems/minimum-window-substring/) Hard | Google |
| [Design Hit Counter](hit_counter.py) | `HitCounter` | [LeetCode 933](https://leetcode.com/problems/number-of-recent-calls/) Easy, similar · [LeetCode 362](https://leetcode.com/problems/design-hit-counter/) Medium 🔒 | Google |

*similar*: the same idea in another task. 🔒: needs LeetCode Premium. 🆕: added later.

Check your work from the repo root:

```bash
uv run pytest topics/11_sliding_window
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>max_sum_subarray</code></summary>Do not re-add the whole window. What changes when it moves one step?</details>
<details><summary><code>longest_unique_substring</code></summary>Keep a set of the window's characters; shrink until the new one fits.</details>
<details><summary><code>min_subarray_len</code></summary>Once the sum is big enough, shrink while it stays big enough.</details>
<details><summary><code>character_replacement</code></summary>Changes needed = window size - count of its most common letter.</details>
<details><summary><code>find_anagrams</code></summary>A window of fixed size and its letter counts. What changes when it moves one step?</details>
<details><summary><code>longest_k_distinct</code></summary>Count the characters in the window. A count that reaches 0 must leave the dict.</details>
<details><summary><code>subarrays_with_k_distinct</code></summary>'Exactly k' is hard for a window, 'at most k' is easy. exactly(k) = at_most(k) - at_most(k - 1).</details>
<details><summary><code>min_window</code></summary>Count what is still missing. When nothing is, shrink from the left.</details>
<details><summary><code>HitCounter</code></summary>A deque: new hits on the right, expired hits leave from the left.</details>
