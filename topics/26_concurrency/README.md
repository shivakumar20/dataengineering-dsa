# 🆕 Concurrency

**For data engineering: medium.** A classic theory question ("threads or processes?"), and daily work when you download many files at once.

| The work is mostly | Use |
|---|---|
| waiting for network, disk or a database | threads (`ThreadPoolExecutor`) or `asyncio` |
| computing in pure Python | processes (`ProcessPoolExecutor`), because of the GIL |

**Tools**
- `Lock`: one thread at a time. `with lock:` always releases it again.
- `Event`: one thread gives a signal, others wait for it.
- `Semaphore(n)`: at most n at the same time.
- `Condition`: wait until something becomes true. Use `while not ready: condition.wait()`, never `if`.
- `queue.Queue(maxsize)`: the ready-made safe queue between producers and consumers.

**Watch out**
- `count += 1` on shared data is not safe without a lock: it is a read, an add and a write.
- *Deadlock:* two threads each hold a lock the other one needs. Always take locks in the same order.
- Do not wait in a loop with `sleep`. Let the thread sleep until it is woken.

The tests give up on a stuck thread after 3 seconds, so a deadlock shows as a failure, not as a frozen terminal.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Print in Order](print_in_order.py) | `PrintInOrder` | [LeetCode 1114](https://leetcode.com/problems/print-in-order/) Easy |
| [Print FooBar Alternately](foo_bar.py) | `FooBar` | [LeetCode 1115](https://leetcode.com/problems/print-foobar-alternately/) Medium |
| [Bounded Blocking Queue](bounded_queue.py) | `BoundedQueue` | [LeetCode 1117](https://leetcode.com/problems/building-h2o/) Medium, similar · [LeetCode 1188](https://leetcode.com/problems/design-bounded-blocking-queue/) Medium 🔒 |
| [Parallel Downloads With a Thread Pool](fetch_all.py) | `fetch_all` | - |

*similar*: the same idea in another task. 🔒: needs LeetCode Premium.

Check your work from the repo root:

```bash
uv run pytest topics/26_concurrency
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>PrintInOrder</code></summary>One Event for 'first is done' and one for 'second is done'.</details>
<details><summary><code>FooBar</code></summary>Two semaphores: one starts open, the other closed. Each side opens the other.</details>
<details><summary><code>BoundedQueue</code></summary>One Condition is enough: wait while full or empty, and notify_all() after every change.</details>
<details><summary><code>fetch_all</code></summary>ThreadPoolExecutor(max_workers=...) with submit() or map(). Where do you catch the exception?</details>
