# Data Engineering Mini-Projects

Bigger, realistic tasks, like the machine-coding and take-home rounds. They combine the earlier topics, and they are the part of this repo most worth showing.

For each one: read the docstring twice, sketch the approach in comments, get the tests green, then clean up names and structure.

**Then answer the follow-ups in a comment**
- What if the data does not fit in memory?
- What if rows are duplicated, late, or malformed?
- Could it run on a stream, or in parallel?
- Where is the bottleneck?

## Problems

| Problem | Function | Online |
|---|---|---|
| [Log Parser and Aggregator](summarize_logs.py) | `summarize_logs` | [LeetCode 811](https://leetcode.com/problems/subdomain-visit-count/) Medium, similar |
| [Deduplicate Keeping the Latest](deduplicate_latest.py) | `deduplicate_latest` | [LeetCode 1890](https://leetcode.com/problems/the-latest-login-in-2020/) Easy, similar |
| [Hash Join](hash_join.py) | `hash_join` | [LeetCode 175](https://leetcode.com/problems/combine-two-tables/) Easy, similar |
| [Sessionize Clickstream Events](sessionize.py) | `sessionize` | [LeetCode 1604](https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/) Medium, similar |
| [LRU Cache](lru_cache.py) | `LRUCache` | [LeetCode 146](https://leetcode.com/problems/lru-cache/) Medium |
| [Sliding-Window Rate Limiter](rate_limiter.py) | `RateLimiter` | [LeetCode 1797](https://leetcode.com/problems/design-authentication-manager/) Medium, similar · [LeetCode 359](https://leetcode.com/problems/logger-rate-limiter/) Easy, similar 🔒 |
| [Pipeline Orchestrator](pipeline.py) | `Pipeline` | [LeetCode 2115](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) Medium, similar |

*similar*: the same idea in another task. 🔒: needs LeetCode Premium.

Check your work from the repo root:

```bash
uv run pytest topics/21_data_engineering_projects
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>summarize_logs</code></summary>split(maxsplit=3) keeps the message in one piece.</details>
<details><summary><code>deduplicate_latest</code></summary>ISO dates compare correctly as plain strings.</details>
<details><summary><code>hash_join</code></summary>Group one side by key, then stream the other.</details>
<details><summary><code>sessionize</code></summary>Sort, then compare each event with the last open session.</details>
<details><summary><code>LRUCache</code></summary>OrderedDict has move_to_end and popitem(last=False). For a challenge: dict + doubly linked list.</details>
<details><summary><code>RateLimiter</code></summary>Your HitCounter, once per user.</details>
<details><summary><code>Pipeline</code></summary>Kahn's algorithm gives the order; two dicts hold results and statuses.</details>
