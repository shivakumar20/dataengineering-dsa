# 🆕 Prefix Sums & Difference Arrays

**For data engineering: high.** Running totals, "between two dates" and overlapping bookings are all this idea. In SQL it is `SUM(x) OVER (ORDER BY day)`.

**Spot it:** many range-sum questions on the same data, "subarray that is divisible by / balanced", or many "add x to this whole range" updates.

**Prefix sum:** pay O(n) once, then answer any range in O(1).

```text
prefix[0] = 0
prefix[i + 1] = prefix[i] + nums[i]
sum of nums[left..right] = prefix[right + 1] - prefix[left]
```

Example: `[3, 1, 4]` gives `[0, 3, 4, 8]`, so the last two items sum to `8 - 3 = 5`.

**Difference array:** the reverse trick. To add x to a whole range, write `+x` where it starts and `-x` just after it ends. One running total at the end gives the final values.

**Prefix sum + dict:** when the same prefix (or the same remainder) comes back, the part in between sums to 0 (or divides evenly).

**Watch out:** the extra 0 at the front removes the special cases at the left edge.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Find the Pivot Index](pivot_index.py) | `pivot_index` | [LeetCode 724](https://leetcode.com/problems/find-pivot-index/) Easy |
| [Range Sum Query](range_sum.py) | `RangeSum` | [LeetCode 303](https://leetcode.com/problems/range-sum-query-immutable/) Easy |
| [Contiguous Array](longest_balanced.py) | `longest_balanced` | [LeetCode 525](https://leetcode.com/problems/contiguous-array/) Medium |
| [Subarray Sums Divisible by K](subarrays_divisible.py) | `subarrays_divisible` | [LeetCode 974](https://leetcode.com/problems/subarray-sums-divisible-by-k/) Medium |
| [Range Sum Query 2D](matrix_sum.py) | `MatrixSum` | [LeetCode 304](https://leetcode.com/problems/range-sum-query-2d-immutable/) Medium |
| [Corporate Flight Bookings](flight_bookings.py) | `flight_bookings` | [LeetCode 1109](https://leetcode.com/problems/corporate-flight-bookings/) Medium |

Check your work from the repo root:

```bash
uv run pytest topics/23_prefix_sums
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>pivot_index</code></summary>Know the total. Then the right side is total - left - current.</details>
<details><summary><code>RangeSum</code></summary>Store the prefix sums with an extra 0 at the front.</details>
<details><summary><code>longest_balanced</code></summary>Count a 0 as -1. What does it mean when the running total comes back to a value you have seen?</details>
<details><summary><code>subarrays_divisible</code></summary>Two prefixes with the same remainder enclose a subarray that divides evenly. How many pairs are there?</details>
<details><summary><code>MatrixSum</code></summary>Big rectangle from the corner, minus the strip above, minus the strip on the left, plus the piece you removed twice.</details>
<details><summary><code>flight_bookings</code></summary>Do not loop over the range. Mark where the seats start and where they stop.</details>
