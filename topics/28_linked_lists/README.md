# 🆕 Linked Lists & Fast/Slow Pointers

**For data engineering: low.** Still a common warm-up in general coding rounds, and quick to learn.

**Spot it:** "linked list", "in place", "cycle", "middle", "n-th from the end".

**Fast and slow:** one pointer moves 1 step, the other 2.
- When fast reaches the end, slow is in the middle.
- In a cycle, fast catches up with slow. Without one, fast falls off the end.
- It works on anything with a "next step", not only on lists: numbers, states, redirects.

**A gap:** start one pointer n steps ahead. When it reaches the end, the other is n steps from the end.

**Reversing** needs three names: previous, current, next. Save `next` *before* you change the link.

**Dummy node:** put a fake node in front of the head, and removing or adding the first node is no longer a special case.

**Watch out:** draw three boxes with arrows before you code. Then test 0, 1 and 2 nodes.

[list_node.py](list_node.py) is ready to use: `ListNode` has the same `val` and `next` as on LeetCode, and `from_list` / `to_list` convert for you.

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Middle of a Linked List](middle_node.py) | `middle_node` | [LeetCode 876](https://leetcode.com/problems/middle-of-the-linked-list/) Easy | - |
| [Linked List Cycle](has_cycle.py) | `has_cycle` | [LeetCode 141](https://leetcode.com/problems/linked-list-cycle/) Easy | - |
| [Start of the Cycle](cycle_start.py) | `cycle_start` | [LeetCode 142](https://leetcode.com/problems/linked-list-cycle-ii/) Medium | - |
| [Happy Number](is_happy.py) | `is_happy` | [LeetCode 202](https://leetcode.com/problems/happy-number/) Easy | - |
| [Find the Duplicate Number](find_duplicate.py) | `find_duplicate` | [LeetCode 287](https://leetcode.com/problems/find-the-duplicate-number/) Medium | - |
| [Remove the Nth Node From the End](remove_nth_from_end.py) | `remove_nth_from_end` | [LeetCode 19](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) Medium | - |
| [Reverse a Linked List](reverse_linked_list.py) | `reverse_linked_list` | [LeetCode 206](https://leetcode.com/problems/reverse-linked-list/) Easy | - |
| [Reverse Part of a Linked List](reverse_between.py) | `reverse_between` | [LeetCode 92](https://leetcode.com/problems/reverse-linked-list-ii/) Medium | - |
| [Merge Two Sorted Lists](merge_two_lists.py) | `merge_two_lists` | [LeetCode 21](https://leetcode.com/problems/merge-two-sorted-lists/) Easy | Microsoft |

Check your work from the repo root:

```bash
uv run pytest topics/28_linked_lists
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>middle_node</code></summary>When fast has taken twice as many steps, where is slow?</details>
<details><summary><code>has_cycle</code></summary>Two runners on a round track. What happens to the faster one?</details>
<details><summary><code>cycle_start</code></summary>After the two meet, start a third pointer at the head and move it and slow one step at a time.</details>
<details><summary><code>is_happy</code></summary>'Goes round in circles' is a cycle, and the next number is the next node.</details>
<details><summary><code>find_duplicate</code></summary>Read nums[i] as 'the next node after i is nums[i]'. Two arrows into one node make a cycle.</details>
<details><summary><code>remove_nth_from_end</code></summary>A gap of n between two pointers, and a dummy node in front of the head.</details>
<details><summary><code>reverse_linked_list</code></summary>Before you change current.next, where do you keep the rest of the list?</details>
<details><summary><code>reverse_between</code></summary>Walk to the node just before `left`. Reverse the part, then connect both of its ends again.</details>
<details><summary><code>merge_two_lists</code></summary>A dummy node and a tail pointer. At the end, attach whatever is left.</details>
