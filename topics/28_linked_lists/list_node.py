"""Linked-list helpers for the problems and tests in this folder. Nothing to solve here."""


class ListNode:
    """One node of a linked list, with the same names as on LeetCode."""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def from_list(values, back_to=None):
    """Turn [1, 2, 3] into 1 -> 2 -> 3 and return the first node (None if empty).

    back_to makes a cycle: the last node links to the node at that index.
    """
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    if back_to is not None:
        nodes[-1].next = nodes[back_to]
    return nodes[0] if nodes else None


def to_list(head):
    """Turn 1 -> 2 -> 3 into [1, 2, 3]."""
    values = []
    while head:
        values.append(head.val)
        head = head.next
        if len(values) > 10_000:
            raise ValueError("this list never ends: some node links back to an earlier one")
    return values
