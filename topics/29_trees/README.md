# 🆕 Trees

**For data engineering: medium to low.** Nested JSON, folders and org charts are trees, so the thinking is useful even when nobody asks for a binary tree.

**Spot it:** parent and children, hierarchy, nested data, "depth", "path from the root".

**DFS (go deep, with recursion).** Three questions solve most problems:
1. What is the answer for an empty node?
2. What do I need from my left and my right child?
3. What do I return to my parent?

**BFS (level by level, with a queue).** Everything in the queue right now is one level. Take out exactly that many nodes, and add their children.

**Binary search tree:** everything on the left is smaller, everything on the right is larger. Visiting *left, node, right* gives sorted order.

**Cost:** O(n) time. The space is the height of the tree: O(log n) when balanced, O(n) for one long chain.

**Watch out:** Python stops at about 1,000 nested calls. For very deep data, use your own stack.

[tree_node.py](tree_node.py) is ready to use: `TreeNode` has the same `val`, `left` and `right` as on LeetCode, and `build_tree` / `tree_to_list` convert for you.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Maximum Depth](max_depth.py) | `max_depth` | [LeetCode 104](https://leetcode.com/problems/maximum-depth-of-binary-tree/) Easy |
| [Invert a Tree](invert_tree.py) | `invert_tree` | [LeetCode 226](https://leetcode.com/problems/invert-binary-tree/) Easy |
| [Path Sum](has_path_sum.py) | `has_path_sum` | [LeetCode 112](https://leetcode.com/problems/path-sum/) Easy |
| [Diameter of a Tree](diameter.py) | `diameter` | [LeetCode 543](https://leetcode.com/problems/diameter-of-binary-tree/) Easy |
| [Level Order Traversal](level_order.py) | `level_order` | [LeetCode 102](https://leetcode.com/problems/binary-tree-level-order-traversal/) Medium |
| [Validate a Binary Search Tree](is_valid_bst.py) | `is_valid_bst` | [LeetCode 98](https://leetcode.com/problems/validate-binary-search-tree/) Medium |
| [Kth Smallest in a Search Tree](kth_smallest.py) | `kth_smallest` | [LeetCode 230](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) Medium |
| [Lowest Common Ancestor](lowest_common_ancestor.py) | `lowest_common_ancestor` | [LeetCode 236](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) Medium |
| [Serialize and Deserialize a Tree](tree_codec.py) | `TreeCodec` | [LeetCode 297](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) Hard |
| [Flatten Nested JSON](flatten_json.py) | `flatten_json` | - |

Check your work from the repo root:

```bash
uv run pytest topics/29_trees
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>max_depth</code></summary>If your children tell you their depth, what is yours?</details>
<details><summary><code>invert_tree</code></summary>Swap the two children, then let each of them do the same.</details>
<details><summary><code>has_path_sum</code></summary>Give each child the amount that is still missing.</details>
<details><summary><code>diameter</code></summary>At each node: depth on the left + depth on the right. Return the depth, but remember the best sum.</details>
<details><summary><code>level_order</code></summary>len(queue) at the start of a round is the size of that level.</details>
<details><summary><code>is_valid_bst</code></summary>Checking only parent and child is not enough. Pass down the limits every value must respect.</details>
<details><summary><code>kth_smallest</code></summary>Left, node, right visits a search tree in sorted order.</details>
<details><summary><code>lowest_common_ancestor</code></summary>Ask both children: did you find p or q? If both say yes, it is you.</details>
<details><summary><code>TreeCodec</code></summary>Write node, left, right, and also write something for every missing child. Then you can read it back in the same order.</details>
<details><summary><code>flatten_json</code></summary>JSON is a tree. Carry the path so far down to the children; a plain value is a leaf.</details>
