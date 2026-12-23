# 🆕 Bits & Maths

**For data engineering: low.** Flags, hashing and partition numbers are built from this.

| Expression | What it does |
|---|---|
| `x & 1` | 1 if x is odd (the last bit) |
| `x >> 1` | half of x, rounded down |
| `1 << k` | 2 to the power k |
| `x & (x - 1)` | removes the lowest 1-bit |
| `x & -x` | keeps only the lowest 1-bit |
| `x ^ x` is 0, `x ^ 0` is x | equal numbers cancel each other |

**XOR trick:** XOR all numbers together, and everything that appears twice disappears. XOR also undoes itself, so prefix XOR works just like prefix sums.

**Fast power:** x^10 is (x^5)^2. Halving the exponent takes only O(log n) steps.

**Sieve:** to find all primes up to n, cross out multiples instead of testing every number.

**Watch out:** Python integers never overflow, and negative numbers behave as if they had endless 1s on the left. If a task says "32 bits", mask with `& 0xFFFFFFFF`.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Number of 1 Bits](count_ones.py) | `count_ones` | [LeetCode 191](https://leetcode.com/problems/number-of-1-bits/) Easy |
| [Single Number](single_number.py) | `single_number` | [LeetCode 136](https://leetcode.com/problems/single-number/) Easy |
| [Single Number III](two_single_numbers.py) | `two_single_numbers` | [LeetCode 260](https://leetcode.com/problems/single-number-iii/) Medium |
| [Counting Bits](count_bits.py) | `count_bits` | [LeetCode 338](https://leetcode.com/problems/counting-bits/) Easy |
| [XOR Queries of a Subarray](xor_queries.py) | `xor_queries` | [LeetCode 1310](https://leetcode.com/problems/xor-queries-of-a-subarray/) Medium |
| [Pow(x, n)](fast_power.py) | `fast_power` | [LeetCode 50](https://leetcode.com/problems/powx-n/) Medium |
| [Count Primes (Sieve)](count_primes.py) | `count_primes` | [LeetCode 204](https://leetcode.com/problems/count-primes/) Medium |

Check your work from the repo root:

```bash
uv run pytest topics/34_bits_and_maths
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>count_ones</code></summary>n & (n - 1) removes one 1. How often can you do that?</details>
<details><summary><code>single_number</code></summary>What is left after you XOR everything?</details>
<details><summary><code>two_single_numbers</code></summary>XOR of all gives a ^ b. Any 1-bit in it is a bit where a and b differ; use it to split the numbers into two groups.</details>
<details><summary><code>count_bits</code></summary>You already know the answer for i >> 1. What does the last bit add?</details>
<details><summary><code>xor_queries</code></summary>Prefix sums, with ^ in place of + and -.</details>
<details><summary><code>fast_power</code></summary>If n is even, x^n is (x*x)^(n/2). What about odd and negative n?</details>
<details><summary><code>count_primes</code></summary>Start crossing out at p * p. Why were the smaller multiples of p crossed out before?</details>
