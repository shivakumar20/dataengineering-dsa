# Object-Oriented Python

Expect one or two OOP questions, and a class to write in any machine-coding round.

**Know before you start**
- Instance method gets `self`; `@classmethod` gets `cls` (alternative constructors); `@staticmethod` gets neither.
- `__repr__` is for developers, `__str__` for users. Define `__eq__` and you lose hashing unless you add `__hash__`.
- `@property` lets you validate an attribute without changing how callers use it.
- `ABC` + `@abstractmethod` stops anyone creating an incomplete subclass.
- `@dataclass` writes `__init__`, `__repr__` and `__eq__` for you.
- Prefer composition (*has a*) over inheritance (*is a*) when unsure.
- With several parents, Python looks methods up in `Class.__mro__` order.

## Problems

| Problem | File | Online |
|---|---|---|
| `BankAccount` | [bank_account.py](bank_account.py) | [LeetCode 2043](https://leetcode.com/problems/simple-bank-system/) Medium, similar |
| `DataSource` | [data_sources.py](data_sources.py) | [HackerRank](https://www.hackerrank.com/challenges/30-abstract-classes/problem) Easy, similar |
| `Inventory` | [inventory.py](inventory.py) | [HackerRank](https://www.hackerrank.com/challenges/class-1-dealing-with-complex-numbers/problem) Medium, similar |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/07_oop
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>BankAccount</code></summary>from_string should return cls(...), not BankAccount(...), so subclasses work.</details>
