# Binary Search

**Spot it:** sorted data, O(log n) required, or "smallest value that still works".

**Idea:** ask a yes/no question whose answers look like `no no no yes yes yes`. Checking the middle rules out half.

**Three uses:** find a value; find a *boundary* (first/last); search over the *answer* itself.

```text
left, right = 0, len(nums) - 1
while left <= right:
    mid = (left + right) // 2
    ...
    left = mid + 1   or   right = mid - 1     # always move past mid
```

**Watch out:** dry-run it on lists of length 1 and 2. In real code, use `bisect_left` / `bisect_right`.

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Binary Search](binary_search.py) | `binary_search` | [LeetCode 704](https://leetcode.com/problems/binary-search/) Easy | - |
| [Search Insert Position](search_insert.py) | `search_insert` | [LeetCode 35](https://leetcode.com/problems/search-insert-position/) Easy | - |
| [First and Last Position](first_and_last.py) | `first_and_last` | [LeetCode 34](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) Medium | - |
| [First Bad Version](first_bad_version.py) | `first_bad_version` | [LeetCode 278](https://leetcode.com/problems/first-bad-version/) Easy | - |
| [Search in Rotated List](search_rotated.py) | `search_rotated` | [LeetCode 33](https://leetcode.com/problems/search-in-rotated-sorted-array/) Medium | Google |
| 🆕 [Search a 2D Matrix](search_matrix.py) | `search_matrix` | [LeetCode 74](https://leetcode.com/problems/search-a-2d-matrix/) Medium | - |
| [Find Peak Element](find_peak.py) | `find_peak` | [LeetCode 162](https://leetcode.com/problems/find-peak-element/) Medium | - |
| [Koko Eating Bananas](min_eating_speed.py) | `min_eating_speed` | [LeetCode 875](https://leetcode.com/problems/koko-eating-bananas/) Medium | Google |
| [Random Pick With Weight](weighted_pick.py) | `weighted_pick` | [LeetCode 528](https://leetcode.com/problems/random-pick-with-weight/) Medium | Meta |

🆕: added later.

Check your work from the repo root:

```bash
uv run pytest topics/15_binary_search
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>search_insert</code></summary>Where is left when the loop ends?</details>
<details><summary><code>first_and_last</code></summary>On a match, save it and keep searching to one side. Run it twice.</details>
<details><summary><code>first_bad_version</code></summary>A boundary search on 1..n.</details>
<details><summary><code>search_rotated</code></summary>One half is always sorted. Is the target inside that half?</details>
<details><summary><code>search_matrix</code></summary>Read it as one long sorted list. divmod(index, cols) gives the row and the column.</details>
<details><summary><code>find_peak</code></summary>If the next value is higher, there is a peak on that side.</details>
<details><summary><code>min_eating_speed</code></summary>Speeds 1..max(piles) look like: too slow ... too slow, fine, fine.</details>
<details><summary><code>weighted_pick</code></summary>Prefix sums, then binary search for the first one greater than roll.</details>
