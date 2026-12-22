"""Binary tree level-order traversal, built from scratch via
breadth-first search: groups node values by depth level, since
BFS naturally visits every node of one level before any node of
the next - unlike a depth-first traversal, which would need
explicit depth tracking and a separate bucket per level anyway."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass

__all__ = ["TreeNode", "level_order", "zigzag_level_order"]


@dataclass
class TreeNode:
    value: object
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


def level_order(root: TreeNode | None) -> list[list[object]]:
    """Returns the values of `root`'s binary tree grouped by
    depth level, each level's values left to right.

    A queue holds the current level's nodes; processing it
    entirely before enqueuing the next level's children is what
    cleanly separates one level's output list from the next - the
    queue's size is captured *before* the loop that drains it,
    since children get pushed onto the same queue during that
    loop and must not be mistaken for part of the current level.
    """
    if root is None:
        return []

    result: list[list[object]] = []
    queue: deque[TreeNode] = deque([root])

    while queue:
        level_size = len(queue)
        level_values = []
        for _ in range(level_size):
            node = queue.popleft()
            level_values.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level_values)

    return result


def zigzag_level_order(root: TreeNode | None) -> list[list[object]]:
    """Returns the same level-order grouping as `level_order`,
    except alternating levels are reversed: the first level reads
    left to right, the second right to left, the third left to
    right again, and so on.

    Reuses `level_order` entirely rather than re-implementing the
    BFS traversal - the zigzag effect is purely a post-processing
    step (reversing every other list), with no change needed to
    how the levels themselves are discovered.
    """
    levels = level_order(root)
    return [level[::-1] if i % 2 == 1 else level for i, level in enumerate(levels)]
