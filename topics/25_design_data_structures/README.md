# 🆕 Design a Data Structure

**For data engineering: medium.** A good chance to show clean class design.

**Spot it:** "design a ... that supports ... in O(1) / O(log n)".

**How to approach it**
1. List the operations and how fast each one must be.
2. One structure rarely does it all. Combine two, and update both on every write.
3. Decide what happens at the edges: missing key, empty, full, duplicate.

| Need | Combine |
|---|---|
| O(1) lookup and O(1) random pick | dict + list |
| O(1) lookup and order of use | dict + linked list (`OrderedDict`) |
| The value *as of* a moment | dict of time-sorted lists + `bisect` |
| Keys that stay sorted (ordered set) | sorted list + `bisect` |
| First in, first out | deque, ring buffer, or two stacks |

**Watch out:** inserting into the middle of a list costs O(n), even after an O(log n) search. At work, `sortedcontainers` solves that.

Elsewhere in this repo: `MinStack` (14), `MedianFinder` (16), `LRUCache` and `RateLimiter` (21).

## Problems

| Problem | Function | Online |
|---|---|---|
| [Queue Using Stacks](queue_with_stacks.py) | `QueueWithStacks` | [LeetCode 232](https://leetcode.com/problems/implement-queue-using-stacks/) Easy |
| [Hash Map From Scratch](my_hash_map.py) | `MyHashMap` | [LeetCode 706](https://leetcode.com/problems/design-hashmap/) Easy |
| [Circular Queue (Ring Buffer)](circular_queue.py) | `CircularQueue` | [LeetCode 622](https://leetcode.com/problems/design-circular-queue/) Medium |
| [Insert, Delete, GetRandom in O(1)](randomized_set.py) | `RandomizedSet` | [LeetCode 380](https://leetcode.com/problems/insert-delete-getrandom-o1/) Medium |
| [Time-Based Key-Value Store](time_map.py) | `TimeMap` | [LeetCode 981](https://leetcode.com/problems/time-based-key-value-store/) Medium |
| [My Calendar (Ordered Set)](my_calendar.py) | `MyCalendar` | [LeetCode 729](https://leetcode.com/problems/my-calendar-i/) Medium |
| [Encode and Decode Strings](string_codec.py) | `StringCodec` | [GFG](https://www.geeksforgeeks.org/problems/encode-and-decode-strings/1) Medium · [LeetCode 271](https://leetcode.com/problems/encode-and-decode-strings/) Medium 🔒 |

🔒: needs LeetCode Premium.

Check your work from the repo root:

```bash
uv run pytest topics/25_design_data_structures
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>QueueWithStacks</code></summary>One stack takes new items, the other gives them out. When do you have to pour one into the other?</details>
<details><summary><code>MyHashMap</code></summary>A list of buckets; key % number_of_buckets picks one. Each bucket is a small list of [key, value].</details>
<details><summary><code>CircularQueue</code></summary>Keep the start index and the count. The next free place is (start + count) % size.</details>
<details><summary><code>RandomizedSet</code></summary>A list gives the random pick, a dict remembers where each value sits. To remove, move the last item into the gap.</details>
<details><summary><code>TimeMap</code></summary>The timestamps of one key arrive sorted, so binary search works: bisect_right.</details>
<details><summary><code>MyCalendar</code></summary>Keep the bookings sorted. bisect finds the neighbours, and only those two can overlap.</details>
<details><summary><code>StringCodec</code></summary>If you first write how long the next string is, you never have to search for its end.</details>
