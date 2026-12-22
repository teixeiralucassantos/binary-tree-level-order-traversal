# binary-tree-level-order-traversal

Binary tree level-order traversal, built entirely from scratch via
breadth-first search, plus a zigzag variant that alternates
direction per level.

## Decisions worth knowing

- **BFS naturally groups nodes by depth level**, which a depth-
  first traversal would need explicit depth tracking and a
  separate bucket per level to replicate - this is the entire
  reason BFS, not DFS, is the natural fit for this problem.
- **The current level's queue size is captured before the drain
  loop starts**, since children get pushed onto the same queue
  during that loop - without capturing `level_size` up front, the
  loop would keep consuming newly-added next-level nodes as part
  of the current level, mixing levels together incorrectly.
- **`zigzag_level_order` reuses `level_order` entirely**, rather
  than re-implementing the traversal with alternating logic baked
  into the BFS loop itself - the zigzag effect is purely a
  post-processing step (reversing every other level's list), which
  keeps the traversal logic itself simple and single-purpose.

## Usage

```python
from binary_tree_level_order_traversal import TreeNode, level_order, zigzag_level_order

tree = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
level_order(tree)         # [[3], [9, 20], [15, 7]]
zigzag_level_order(tree)  # [[3], [20, 9], [15, 7]]
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: an org-chart-printing
scenario and a zigzag-ordering scenario, the classic textbook
example for both functions, degenerate cases, and 100 random trees
matched against an independent recursive pre-order walk that
tracks depth explicitly.

- `test_many_random_trees_match_a_depth_tracking_recursive_walk`
  is the strongest available correctness check - confirming the
  queue-draining BFS correctly separates each level from the next,
  with the zigzag reversal verified as a direct transformation of
  the same expected levels.

## Known limitations

- This operates on the plain `TreeNode` dataclass defined in this
  project; it does not provide adapters for other tree
  representations (nested tuples, dicts, a different library's
  node class).
- Node values are compared and returned as-is (via Python's own
  equality and list operations), so values must be meaningfully
  comparable/printable for the results to be useful, but no type
  restriction is enforced.
