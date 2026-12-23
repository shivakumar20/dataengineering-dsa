"""Binary-tree helpers for the problems and tests in this folder. Nothing to solve here."""

from collections import deque


class TreeNode:
    """One node of a binary tree, with the same names as on LeetCode."""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values):
    """Build a tree from its levels, left to right. None means "no child here".

    build_tree([1, 2, 3, None, 4]): 1 has the children 2 and 3, and 2 has only a right child, 4.
    """
    if not values:
        return None
    root = TreeNode(values[0])
    parents, rest = deque([root]), iter(values[1:])
    for left in rest:
        parent = parents.popleft()
        right = next(rest, None)
        if left is not None:
            parent.left = TreeNode(left)
            parents.append(parent.left)
        if right is not None:
            parent.right = TreeNode(right)
            parents.append(parent.right)
    return root


def tree_to_list(root):
    """The reverse of build_tree."""
    values, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        values.append(node.val if node else None)
        if node:
            queue.extend([node.left, node.right])
    while values and values[-1] is None:
        values.pop()
    return values


def find_node(root, val):
    """Return the node that holds val, or None."""
    if root is None or root.val == val:
        return root
    return find_node(root.left, val) or find_node(root.right, val)
