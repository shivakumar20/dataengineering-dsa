# Stack & Queue

**Spot a stack:** nesting, matching pairs, "undo", "most recent". Last in, first out: a list with `append` / `pop`.

**Spot a queue:** "in order of arrival", streams, level by level. First in, first out: `collections.deque` with `append` / `popleft`. Never `list.pop(0)`; it is O(n).

**Monotonic deque:** keep only items that could still become the answer. When a bigger item arrives, smaller ones before it can never be a window's maximum, so drop them.

Next-greater-element problems: [topic 27](../27_monotonic_stack/).

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Valid Parentheses](is_valid_parentheses.py) | `is_valid_parentheses` | [LeetCode 20](https://leetcode.com/problems/valid-parentheses/) Easy | Microsoft, Goldman Sachs |
| [Minimum Remove to Make Valid](min_remove_to_valid.py) | `min_remove_to_valid` | [LeetCode 1249](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) Medium | Meta |
| [Min Stack](min_stack.py) | `MinStack` | [LeetCode 155](https://leetcode.com/problems/min-stack/) Medium | Microsoft |
| 🆕 [Evaluate Reverse Polish Notation](evaluate_rpn.py) | `evaluate_rpn` | [LeetCode 150](https://leetcode.com/problems/evaluate-reverse-polish-notation/) Medium | - |
| 🆕 [Decode String](decode_string.py) | `decode_string` | [LeetCode 394](https://leetcode.com/problems/decode-string/) Medium | - |
| [Sliding Window Maximum](max_sliding_window.py) | `max_sliding_window` | [LeetCode 239](https://leetcode.com/problems/sliding-window-maximum/) Hard | Uber |

🆕: added later.

Check your work from the repo root:

```bash
uv run pytest topics/14_stack_and_queue
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>is_valid_parentheses</code></summary>Push opening brackets. A closing one must match the top.</details>
<details><summary><code>min_remove_to_valid</code></summary>Keep the *indices* of unmatched '(' on the stack.</details>
<details><summary><code>MinStack</code></summary>Store the minimum so far next to each value.</details>
<details><summary><code>evaluate_rpn</code></summary>Numbers go on the stack; an operator takes two off. Which of them is on the left? (Your truncating_divide from topic 08 helps.)</details>
<details><summary><code>decode_string</code></summary>At '[', put what you have so far and the number on the stack and start again. What happens at ']'?</details>
<details><summary><code>max_sliding_window</code></summary>A deque of indices whose values decrease. The front is always the maximum.</details>
