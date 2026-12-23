# How I work through this repo

## One problem

1. Read the topic's `README.md`.
2. Open the problem file. Say the brute force and its complexity out loud.
3. Replace `raise NotImplementedError` with a solution.
4. Test it: `uv run pytest topics/09_hashing -k two_sum`
5. Stuck for 20 minutes? Open the hint, then ask Claude for a nudge.
6. Green? Fill in the notes at the bottom of the file, and ask Claude for a review.
7. Submit it online.

## Submit it online

The link is in the problem file, after `Online:`. You need a free account on each site.

1. Copy the body of your function into the method that the site gives you. Keep their names:

   ```python
   class Solution:
       def twoSum(self, nums, target):
           ...  # the body of two_sum goes here
   ```

2. Put imports and helper functions above the class.
3. Accepted? Change `[ ]` to `[x]` in [PROBLEMS.md](PROBLEMS.md).

Good to know:

- `There:` in the problem file says what is different online, for example "return -1 instead of None".
- *Similar online* is another task with the same idea. Solve it from an empty editor, as extra practice.
- HackerRank and CSES tasks often read the input and print the answer, instead of calling a function.
- *Time Limit Exceeded* means correct, but too slow. Look at the `Target:` line in the file.
- *Wrong Answer*? The site shows the input that failed. Add it to the `test_*.py` file here, then fix your code.

## Asking Claude

- "Start topic 09": a short lesson, then the first problem
- "Give me a hint for two_sum": a nudge, not the answer
- "Review two_sum": correctness, complexity, style, and an interviewer's follow-up
- "Quiz me on topic 09" or "Mock interview": practice without looking
- "Which pattern is this?" plus a question you found: practice for [PATTERNS.md](PATTERNS.md)

## Commit and push

One commit per solved problem (or per warm-up file), pushed at the end of each session:

```bash
git add topics/09_hashing/two_sum.py
git commit -m "hashing: solve two sum"
```

After finishing a topic:

```bash
uv run python progress.py
git add README.md PROBLEMS.md
git commit -m "docs: finish hashing"
git push
```

## Pace

| Week | Topics |
|---|---|
| 1 | 01-05 warm-ups |
| 2 | 06-08 core Python, 09 hashing |
| 3 | 10-13 two pointers, sliding window, sorting, intervals |
| 4 | 14-17 stack and queue, binary search, heap, greedy |
| 5 | 18-20 dynamic programming, topological sort, matrix |
| 6 | 21 projects |
| 7 | 23-27 prefix sums, streaming, design, concurrency, monotonic stack |
| 8 | 22 theory, mock interviews, redo everything that needed a hint |

**Next:** 28-34, if your target company also has general coding rounds. 35-38 only for completeness.

**Short on time?** 08, 09, 11, 12, 13, 16, 23, then the problems tagged with your target company.

Revisit each solved problem after about 3 days and again after 2 weeks, starting from an empty function.
