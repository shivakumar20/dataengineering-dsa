"""Graph helpers for clone_graph and its test. Nothing to solve here."""

from collections import deque


class Node:
    """One node of a graph, with the same names as on LeetCode."""

    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def build_graph(neighbours):
    """neighbours[i] lists the numbers that node i + 1 is connected to. Return node 1, or None."""
    nodes = [Node(number) for number in range(1, len(neighbours) + 1)]
    for node, numbers in zip(nodes, neighbours):
        node.neighbors = [nodes[number - 1] for number in numbers]
    return nodes[0] if nodes else None


def all_nodes(start):
    """Return every node that can be reached from start, nearest first."""
    found, queue = [], deque([start] if start else [])
    seen = {id(start)}
    while queue:
        node = queue.popleft()
        found.append(node)
        for neighbour in node.neighbors:
            if id(neighbour) not in seen:
                seen.add(id(neighbour))
                queue.append(neighbour)
    return found
