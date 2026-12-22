import random

from binary_tree_level_order_traversal import TreeNode, level_order, zigzag_level_order


def _random_tree(rng, depth, max_depth):
    if depth >= max_depth or rng.random() < 0.3:
        return None
    return TreeNode(
        rng.randint(0, 100),
        _random_tree(rng, depth + 1, max_depth),
        _random_tree(rng, depth + 1, max_depth),
    )


def _brute_level_order(root):
    levels = []

    def walk(node, depth):
        if node is None:
            return
        if depth == len(levels):
            levels.append([])
        levels[depth].append(node.value)
        walk(node.left, depth + 1)
        walk(node.right, depth + 1)

    walk(root, 0)
    return levels


class TestLevelOrder:
    def test_a_classic_three_level_tree(self):
        tree = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        assert level_order(tree) == [[3], [9, 20], [15, 7]]

    def test_an_empty_tree(self):
        assert level_order(None) == []

    def test_a_single_node(self):
        assert level_order(TreeNode(1)) == [[1]]

    def test_a_left_leaning_tree(self):
        tree = TreeNode(1, TreeNode(2, TreeNode(3)))
        assert level_order(tree) == [[1], [2], [3]]


class TestZigzagLevelOrder:
    def test_a_classic_three_level_tree(self):
        tree = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        assert zigzag_level_order(tree) == [[3], [20, 9], [15, 7]]

    def test_an_empty_tree(self):
        assert zigzag_level_order(None) == []

    def test_a_single_node_level_is_unaffected(self):
        assert zigzag_level_order(TreeNode(1)) == [[1]]


class TestRandomStressAgainstBruteForce:
    def test_many_random_trees_match_a_depth_tracking_recursive_walk(self):
        """The core correctness property: the BFS-based grouping
        must match an independent recursive pre-order walk that
        tracks depth explicitly and buckets values by depth -
        confirming the queue-draining BFS correctly separates each
        level's values from the next, including the zigzag
        post-processing reversal applied on top."""
        rng = random.Random(1)
        for _ in range(100):
            tree = _random_tree(rng, 0, 5)
            expected = _brute_level_order(tree)
            assert level_order(tree) == expected
            expected_zigzag = [
                level[::-1] if i % 2 == 1 else level for i, level in enumerate(expected)
            ]
            assert zigzag_level_order(tree) == expected_zigzag
