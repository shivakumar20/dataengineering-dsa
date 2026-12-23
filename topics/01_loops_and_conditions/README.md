# Loops & Conditions

Get your hands moving again: `for`, `while`, `if/elif/else`, `%` and `//`.

**Know before you start**
- `range(start, stop, step)` never includes `stop`.
- `n % 10` gives the last digit, `n // 10` removes it. That pair solves most digit problems.
- `//` rounds *down*, so `-7 // 2 == -4`. Take `abs(n)` before peeling digits.
- `divmod(a, b)` returns quotient and remainder together.
- A loop that halves `n` each time runs O(log n) times.

**Say it out loud:** what happens for 0, 1 and a negative number?

## Problems

| Problem | File | Online |
|---|---|---|
| `is_prime` | [number_checks.py](number_checks.py) | [GFG](https://www.geeksforgeeks.org/problems/prime-number2314/1) Easy |
| `is_leap_year` | [number_checks.py](number_checks.py) | [GFG](https://www.geeksforgeeks.org/problems/leap-year0943/1) Basic |
| `is_power_of_two` | [number_checks.py](number_checks.py) | [LeetCode 231](https://leetcode.com/problems/power-of-two/) Easy |
| `is_perfect_square` | [number_checks.py](number_checks.py) | [LeetCode 367](https://leetcode.com/problems/valid-perfect-square/) Easy |
| `is_armstrong` | [number_checks.py](number_checks.py) | [GFG](https://www.geeksforgeeks.org/problems/armstrong-numbers2727/1) Easy |
| `have_opposite_signs` | [number_checks.py](number_checks.py) | [LeetCode 1822](https://leetcode.com/problems/sign-of-the-product-of-an-array/) Easy, similar |
| `largest_of_three` | [number_checks.py](number_checks.py) | [GFG](https://www.geeksforgeeks.org/problems/greatest-of-three-numbers2520/1) Basic |
| `count_digits` | [digit_problems.py](digit_problems.py) | [GFG](https://www.geeksforgeeks.org/problems/count-total-digits-in-a-number/1) Easy |
| `sum_of_digits` | [digit_problems.py](digit_problems.py) | [GFG](https://www.geeksforgeeks.org/problems/sum-of-digits1742/1) Easy |
| `reverse_integer` | [digit_problems.py](digit_problems.py) | [LeetCode 7](https://leetcode.com/problems/reverse-integer/) Medium |
| `is_palindrome_number` | [digit_problems.py](digit_problems.py) | [LeetCode 9](https://leetcode.com/problems/palindrome-number/) Easy |
| `count_digit` | [digit_problems.py](digit_problems.py) | [LeetCode 3895](https://leetcode.com/problems/count-digit-appearances/) Medium, similar |
| `fizz_buzz` | [sequences_and_math.py](sequences_and_math.py) | [LeetCode 412](https://leetcode.com/problems/fizz-buzz/) Easy |
| `even_numbers` | [sequences_and_math.py](sequences_and_math.py) | [LeetCode 1523](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/) Easy, similar |
| `fibonacci` | [sequences_and_math.py](sequences_and_math.py) | [GFG](https://www.geeksforgeeks.org/problems/print-first-n-fibonacci-numbers1002/1) Basic · [LeetCode 509](https://leetcode.com/problems/fibonacci-number/) Easy, similar |
| `sum_of_naturals` | [sequences_and_math.py](sequences_and_math.py) | [GFG](https://www.geeksforgeeks.org/problems/reverse-coding2452/1) Basic |
| `factorial` | [sequences_and_math.py](sequences_and_math.py) | [GFG](https://www.geeksforgeeks.org/problems/factorial5739/1) Basic |
| `trailing_zeros_in_factorial` | [sequences_and_math.py](sequences_and_math.py) | [LeetCode 172](https://leetcode.com/problems/factorial-trailing-zeroes/) Medium |
| `gcd` | [sequences_and_math.py](sequences_and_math.py) | [GFG](https://www.geeksforgeeks.org/problems/gcd-of-two-numbers3459/1) Basic |
| `lcm` | [sequences_and_math.py](sequences_and_math.py) | [GFG](https://www.geeksforgeeks.org/problems/lcm-of-two-numbers/1) Easy |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/01_loops_and_conditions
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>trailing_zeros_in_factorial</code></summary>Each trailing zero needs a factor 5. How many multiples of 5, 25, 125... are there?</details>
<details><summary><code>gcd</code></summary>Euclid: gcd(a, b) == gcd(b, a % b).</details>
