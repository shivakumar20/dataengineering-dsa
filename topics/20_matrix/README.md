# Matrix

**Spot it:** a grid, table, image or board.

**Know before you start**
- `grid[row][col]`: rows first. `rows, cols = len(grid), len(grid[0])`.
- `zip(*grid)` turns columns into rows.
- Create grids with `[[0] * cols for _ in range(rows)]`; never multiply the outer list.
- Check `0 <= r < rows and 0 <= c < cols` before you read a neighbour.
- For walking patterns, name the borders `top, bottom, left, right` and shrink them.

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Transpose](transpose.py) | `transpose` | [LeetCode 867](https://leetcode.com/problems/transpose-matrix/) Easy | - |
| [Rotate 90 Degrees](rotate_90.py) | `rotate_90` | [LeetCode 48](https://leetcode.com/problems/rotate-image/) Medium | - |
| [Set Matrix Zeroes](set_zeroes.py) | `set_zeroes` | [LeetCode 73](https://leetcode.com/problems/set-matrix-zeroes/) Medium | Microsoft |
| [Spiral Matrix](spiral_order.py) | `spiral_order` | [LeetCode 54](https://leetcode.com/problems/spiral-matrix/) Medium | Microsoft, Goldman Sachs |

Check your work from the repo root:

```bash
uv run pytest topics/20_matrix
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>transpose</code></summary>Write the loops first, then the zip version.</details>
<details><summary><code>rotate_90</code></summary>Reverse the rows, then transpose.</details>
<details><summary><code>set_zeroes</code></summary>Find all zeros first; if you change as you go, you create new ones.</details>
<details><summary><code>spiral_order</code></summary>Four borders. Check again before going left and up, or single rows repeat.</details>
