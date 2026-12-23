# 🆕 Streaming & Sampling

**For data engineering: high.** This is how Kafka, Flink and Spark jobs think: one pass, little memory, data that never ends.

**Spot it:** "stream", "does not fit in memory", "one pass", "so far", "approximately".

| You need | Keep | Memory |
|---|---|---|
| Average of the last k values | a deque and a running sum | O(k) |
| k-th largest so far | a min-heap of size k | O(k) |
| Values above 1/k of the stream | k - 1 candidates with counters | O(k) |
| A fair random sample | a reservoir of k items | O(k) |
| Mean and variance | count, mean, sum of squared distances | O(1) |
| "Have I seen this key?" | a Bloom filter | fixed |
| Median so far | two heaps ([topic 16](../16_heap/)) | O(n) |

**Fair sample, k = 1:** keep the 1st item. Replace it by the 2nd with chance 1/2, by the 3rd with chance 1/3, and so on. In the end every item had the same chance.

**Mergeable state:** if two partial results can be combined, the job can run in parallel. Counts and sums merge. A mean alone does not; a mean *with its count* does.

**Watch out:** an exact answer often needs O(n) memory. Ask whether "almost right" is good enough.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Moving Average From a Stream](moving_average.py) | `MovingAverage` | [LeetCode 2090](https://leetcode.com/problems/k-radius-subarray-averages/) Medium, similar · [LeetCode 346](https://leetcode.com/problems/moving-average-from-data-stream/) Easy 🔒 |
| [Kth Largest in a Stream](kth_largest_stream.py) | `KthLargestStream` | [LeetCode 703](https://leetcode.com/problems/kth-largest-element-in-a-stream/) Easy |
| [First Unique in a Stream](first_unique_in_stream.py) | `first_unique_in_stream` | [GFG](https://www.geeksforgeeks.org/problems/first-non-repeating-character-in-a-stream1216/1) Medium |
| [Majority Element II (Heavy Hitters)](heavy_hitters.py) | `heavy_hitters` | [LeetCode 229](https://leetcode.com/problems/majority-element-ii/) Medium |
| [Reservoir Sampling](reservoir_sample.py) | `reservoir_sample` | [LeetCode 382](https://leetcode.com/problems/linked-list-random-node/) Medium, similar |
| [Running Mean and Variance](running_stats.py) | `RunningStats` | - |
| [Bloom Filter](bloom_filter.py) | `BloomFilter` | [LeetCode 705](https://leetcode.com/problems/design-hashset/) Easy, similar |

*similar*: the same idea in another task. 🔒: needs LeetCode Premium.

Check your work from the repo root:

```bash
uv run pytest topics/24_streaming_and_sampling
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>MovingAverage</code></summary>Do not add up the window again. What enters, and what leaves?</details>
<details><summary><code>KthLargestStream</code></summary>Only the k largest can ever matter. Which one of them do you look at?</details>
<details><summary><code>first_unique_in_stream</code></summary>A queue of candidates plus counts. Drop candidates from the front only when they repeat.</details>
<details><summary><code>heavy_hitters</code></summary>At most two values can fill more than a third. Keep two candidates with counters, then count again to check them.</details>
<details><summary><code>reservoir_sample</code></summary>Fill the reservoir with the first k. Item number i (counting from 1) should get in with chance k / i, taking a random place.</details>
<details><summary><code>RunningStats</code></summary>Look up Welford's algorithm. For merge, the distance between the two means also adds to the spread.</details>
<details><summary><code>BloomFilter</code></summary>hash((i, item)) % bits gives a different position for each i.</details>
