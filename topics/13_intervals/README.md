# Intervals

**Spot it:** `[start, end]` pairs, meetings, sessions, bookings, "overlap", "merge", "free time".

**Idea:** sort by start; then only neighbours can overlap.

- Overlap test: `next.start <= current.end` (or `<` if touching does not count; *ask*).
- When merging, the new end is `max(both ends)`, since one interval can sit inside another.
- To *keep the most* intervals, sort by **end** instead.
- "How many at once?": treat starts as +1 and ends as -1, and sweep through time.
- Two sorted lists of intervals: walk through both, with one pointer each.

You will use this on the job for sessions, downtime windows and slowly changing dimensions.

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Merge Intervals](merge_intervals.py) | `merge_intervals` | [LeetCode 56](https://leetcode.com/problems/merge-intervals/) Medium | Google, Amazon, Meta, Microsoft, Flipkart, Uber, Goldman Sachs |
| [Insert Interval](insert_interval.py) | `insert_interval` | [LeetCode 57](https://leetcode.com/problems/insert-interval/) Medium | - |
| 🆕 [Interval List Intersections](interval_intersection.py) | `interval_intersection` | [LeetCode 986](https://leetcode.com/problems/interval-list-intersections/) Medium | - |
| [Meeting Rooms](can_attend_all.py) | `can_attend_all` | [GFG](https://www.geeksforgeeks.org/problems/attend-all-meetings/1) Easy · [LeetCode 252](https://leetcode.com/problems/meeting-rooms/) Easy 🔒 | Uber |
| [Meeting Rooms II](min_meeting_rooms.py) | `min_meeting_rooms` | [GFG](https://www.geeksforgeeks.org/problems/attend-all-meetings-ii/1) Medium · [LeetCode 253](https://leetcode.com/problems/meeting-rooms-ii/) Medium 🔒 | Amazon, Meta, Uber |
| [Non-overlapping Intervals](erase_overlaps.py) | `erase_overlaps` | [LeetCode 435](https://leetcode.com/problems/non-overlapping-intervals/) Medium | - |

🔒: needs LeetCode Premium. 🆕: added later.

Check your work from the repo root:

```bash
uv run pytest topics/13_intervals
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>merge_intervals</code></summary>Compare each interval only with the last one in your result.</details>
<details><summary><code>insert_interval</code></summary>Three phases: entirely before, overlapping, entirely after.</details>
<details><summary><code>interval_intersection</code></summary>One pointer per list. The overlap is [max of the starts, min of the ends]. Which pointer moves on?</details>
<details><summary><code>can_attend_all</code></summary>Sort, then compare neighbours.</details>
<details><summary><code>min_meeting_rooms</code></summary>Sort starts and ends separately, or keep a heap of end times.</details>
<details><summary><code>erase_overlaps</code></summary>Sort by end. Keeping the one that ends first leaves the most room.</details>
