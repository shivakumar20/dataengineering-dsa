"""Complexity quiz.

Work out the time complexity of each snippet, then replace None in ANSWERS.
Use exactly one of these strings:

    "O(1)"  "O(log n)"  "O(n)"  "O(n log n)"  "O(n^2)"  "O(2^n)"

The answers are in the test file, so no peeking.
"""

QUESTIONS = """
q1   for x in nums: total += x                       # len(nums) == n
q2   for i in range(n):
         for j in range(i): work()
q3   while n > 1: n //= 2
q4   for x in a: if x in b: hits += 1                # a and b are lists of length n
q5   for x in a: if x in b: hits += 1                # b is a set
q6   nums.sort(); return nums[-1]
q7   for right in range(n):
         while window_is_bad(): left += 1            # left never moves back, check is O(1)
q8   while queue: queue.pop(0)                       # queue is a list of length n
q9   def fib(n): return n if n < 2 else fib(n-1) + fib(n-2)   # tightest option above
q10  the same fib with @lru_cache
q11  return heap[0]
q12  for x in nums: heapq.heappush(heap, x)          # heap starts empty
q13  heapq.heapify(nums)
q14  def total(a): return a[0] + total(a[1:]) if a else 0
"""

ANSWERS = {
    "q1": None,
    "q2": None,
    "q3": None,
    "q4": None,
    "q5": None,
    "q6": None,
    "q7": None,
    "q8": None,
    "q9": None,
    "q10": None,
    "q11": None,
    "q12": None,
    "q13": None,
    "q14": None,
}
