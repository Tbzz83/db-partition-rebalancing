from typing import Any

from utils.segment_tree import SegmentTree
from .partition import Partition

class Partitions:
    """
    This type holds the underlying segment tree data structure
    which can be used to fetch partitions from a key by searching the 
    segment tree ranges
    """
    def __init__(self, key_ranges: list[tuple[int,int]]) -> None:
        self.seg_tree: SegmentTree = SegmentTree(key_ranges)
        leaves = self.seg_tree.get_leaves()
        for i, leaf in enumerate(leaves):
            partition = Partition(i,leaf.start, leaf.end)
            leaf.data = partition

    def __len__(self):
        """
        Return the number of leaves of the segment tree, i.e the number
        of partitions (not total nodes in the tree)
        """
        return self.seg_tree.num_leaves

    def num_total_nodes(self):
        """
        Returns the number of total nodes in the segment tree, including leaf nodes
        """

        return self.seg_tree.num_nodes

    def get_partition_from_key(self, k: int) -> Partition | None:
        node = self.seg_tree.get_node(k)

        if not node:
            return None

        part = node.data

        if not part:
            return None

        return part

    def get_all_partitions(self) -> list[Any]:
        return list(map(lambda x: x.data , self.seg_tree.get_leaves()))

    def print_tree(self):
        self.seg_tree.print_tree()
