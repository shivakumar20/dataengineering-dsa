# Strings

String cleaning is daily data-engineering work and a favourite opening question.

**Know before you start**
- Strings are immutable. `s += x` in a loop can copy the string each time; collect parts in a list and `"".join(parts)`.
- `split()` with no argument swallows repeated spaces; `split(" ")` does not.
- Slicing `s[::-1]` reverses, and costs O(n) time *and* space.
- `isalnum()`, `isdigit()`, `lower()`, `strip()` do most of the cleaning.
- `ord("c") - ord("a")` turns a letter into 0-25.

**Ask the interviewer:** does case matter? Do spaces and punctuation count?

## Problems

| Problem | File | Online |
|---|---|---|
| `reverse_string` | [string_basics.py](string_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/reverse-a-string/1) Basic |
| `count_vowels` | [string_basics.py](string_basics.py) | [LeetCode 1704](https://leetcode.com/problems/determine-if-string-halves-are-alike/) Easy, similar |
| `count_consonants` | [string_basics.py](string_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/consonants-and-vowels-check-java/1) Easy, similar |
| `mask_vowels` | [string_basics.py](string_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/remove-vowels-from-string1446/1) Basic, similar |
| `remove_spaces` | [string_basics.py](string_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/remove-spaces0128/1) Basic |
| `keep_alphanumeric` | [string_basics.py](string_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/remove-all-characters-other-than-alphabets4923/1) Basic, similar |
| `title_case` | [string_basics.py](string_basics.py) | [LeetCode 2129](https://leetcode.com/problems/capitalize-the-title/) Easy, similar |
| `remove_duplicate_chars` | [string_basics.py](string_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/remove-all-duplicates-from-a-given-string4321/1) Easy |
| `run_length_encode` | [string_basics.py](string_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/run-length-encoding/1) Easy · [LeetCode 443](https://leetcode.com/problems/string-compression/) Medium, similar |
| `count_words` | [word_problems.py](word_problems.py) | [LeetCode 434](https://leetcode.com/problems/number-of-segments-in-a-string/) Easy |
| `longest_word_length` | [word_problems.py](word_problems.py) | [GFG](https://www.geeksforgeeks.org/problems/display-longest-name0853/1) Basic, similar |
| `reverse_words` | [word_problems.py](word_problems.py) | [LeetCode 151](https://leetcode.com/problems/reverse-words-in-a-string/) Medium |
| `is_palindrome` | [string_comparison.py](string_comparison.py) | [LeetCode 125](https://leetcode.com/problems/valid-palindrome/) Easy |
| `common_characters` | [string_comparison.py](string_comparison.py) | [LeetCode 1002](https://leetcode.com/problems/find-common-characters/) Easy, similar |
| `is_rotation` | [string_comparison.py](string_comparison.py) | [LeetCode 796](https://leetcode.com/problems/rotate-string/) Easy |
| `add_strings` | [string_parsing.py](string_parsing.py) | [LeetCode 415](https://leetcode.com/problems/add-strings/) Easy |
| `string_to_integer` | [string_parsing.py](string_parsing.py) | [LeetCode 8](https://leetcode.com/problems/string-to-integer-atoi/) Medium |
| `roman_to_integer` | [string_parsing.py](string_parsing.py) | [LeetCode 13](https://leetcode.com/problems/roman-to-integer/) Easy |
| `excel_column_number` | [string_parsing.py](string_parsing.py) | [LeetCode 171](https://leetcode.com/problems/excel-sheet-column-number/) Easy |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/02_strings
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>is_rotation</code></summary>Look for b inside a + a.</details>
<details><summary><code>add_strings</code></summary>Walk from the right with a carry, as on paper. Do not forget the last carry.</details>
<details><summary><code>roman_to_integer</code></summary>A symbol smaller than the one on its right is subtracted.</details>
<details><summary><code>excel_column_number</code></summary>It is a base-26 number with digits 1-26.</details>
