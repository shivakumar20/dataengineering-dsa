# Functions & Pythonic Code

The part of Python that theory rounds dig into, learned by writing it.

**Know before you start**
- `*args` collects extra positional arguments in a tuple; `**kwargs` collects extra keyword arguments in a dict.
- A **closure** is an inner function that remembers variables from the function around it. Use `nonlocal` to change them.
- A **decorator** takes a function and returns a wrapped one. Always use `functools.wraps`.
- A **generator** uses `yield` and produces one item at a time, so it can stream a file bigger than memory.
- A **context manager** guarantees cleanup, even when an error is raised.
- Catch specific exceptions. `else` runs when nothing failed; `finally` always runs.

**Try in a scratch file:** comprehensions, `enumerate`, `zip`, `any`/`all`, `:=`, `f"{x=}"`, `match`, `functools.partial`.

## Problems

| Problem | File | Online |
|---|---|---|
| `make_counter` | [closures_and_decorators.py](closures_and_decorators.py) | - |
| `call_logger` | [closures_and_decorators.py](closures_and_decorators.py) | [HackerRank](https://www.hackerrank.com/challenges/standardize-mobile-number-using-decorators/problem) Easy, similar |
| `retry` | [closures_and_decorators.py](closures_and_decorators.py) | - |
| `memoize` | [closures_and_decorators.py](closures_and_decorators.py) | - |
| `read_in_batches` | [generators.py](generators.py) | - |
| `running_total` | [generators.py](generators.py) | [LeetCode 1480](https://leetcode.com/problems/running-sum-of-1d-array/) Easy |
| `parse_valid_rows` | [generators.py](generators.py) | - |
| `safe_divide` | [files_and_errors.py](files_and_errors.py) | [HackerRank](https://www.hackerrank.com/challenges/exceptions/problem) Easy, similar |
| `total_by_category` | [files_and_errors.py](files_and_errors.py) | [LeetCode 1741](https://leetcode.com/problems/find-total-time-spent-by-each-employee/) Easy, similar |
| `json_lines_to_dicts` | [files_and_errors.py](files_and_errors.py) | - |
| `Transaction` | [files_and_errors.py](files_and_errors.py) | - |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/06_functions_and_pythonic_code
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>call_logger</code></summary>Three levels: call_logger(log) -> decorator(func) -> wrapper(*args, **kwargs).</details>
