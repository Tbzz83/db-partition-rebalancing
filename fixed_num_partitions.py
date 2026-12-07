# TODO
# Use segment tree or other data structure for storing key ranges per node so the Manager 
# can assign them properly

from typing import Any
from __init__ import logger

from segment_tree import SegmentTree
from node import Node

class Partition:
    def __init__(self, id: int, start: int, end: int) -> None:
        self.id: int = id
        self.start: int = start
        self.end: int = end
        self.size: int = 0
        self.keys = set()
        self.node: Node|None = None

    def in_range(self, key: int):
        return self.start <= key <= self.end

    def add_key(self, key: int):
        if self.in_range(key):
            self.keys.add(key)
            self.size += 1
            return

        raise Exception(f"Key {key} cannot be allocated to this partition {self}")

    def remove_key(self, key: int):
        if self.in_range(key):
            self.keys.remove(key)
            self.size -= 1
            return

    def __repr__(self) -> str:
        s = ""
        if self.node:
            s += f"node: {self.node.id}, "
        s += f"""start: {self.start}, end: {self.end}, size: {self.size}, keys: {self.keys}"""
        return s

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

class Manager:
    def __init__(self, num_partitions: int, num_keys: int, num_nodes: int) -> None:
        self.partitions: Partitions = self.init_partitions(num_partitions, num_keys)
        self.nodes: list[Node] = self.init_nodes(num_nodes)
        self.num_active_keys: int = 0

    def get_partition_from_key(self, k: int) -> Partition|None:
        logger.info(f"fetching partition from key {k}")
        return self.partitions.get_partition_from_key(k)

    def get_node_from_key(self, k: int) -> Node|None:
        part = self.get_partition_from_key(k)
        if part:
            logger.info(f"fetching node from key {k}")
            return part.node
        
        logger.warning(f"key {k} does not exist")

    def add_keys(self, keys: list[int]):
        for k in keys:
            self.add_key(k)

    def add_key(self, k: int):
        part = self.partitions.get_partition_from_key(k)
        if not part:
            logger.warning(f"no partition exists from key {k}")
            return

        logger.info(f"adding key {k} to partitions")
        part.add_key(k)
        self.num_active_keys += 1

    def remove_key(self, k: int):
        part = self.partitions.get_partition_from_key(k)
        if not part:
            logger.warning(f"no partition exists from key {k}")
            return

        logger.info(f"removing key {k} from partitions")
        part.remove_key(k)
        self.num_active_keys -= 1

    def init_partitions(self, num_partitions: int, num_keys: int):
        num_keys_per_partition = int(num_keys // num_partitions)
        start, end = int(0), int(0) + int(num_keys_per_partition)

        key_ranges = []
        for _ in range(num_partitions):
            key_ranges.append((start,end))

            start = end + 1
            end = end + num_keys_per_partition

        return Partitions(key_ranges)

    def max_parts_per_node(self) -> int:
        return len(self.partitions) // len(self.nodes)

    def stat(self):
        logger.info(f"""stat:
\tnum nodes: {len(self.nodes)} 
\tmax partitions per node: {self.max_parts_per_node()}""")

    def scale_up_nodes(self):
        logger.info(f"scaling up nodes")
        self.nodes.append(Node())
        Manager.balance_partitions(self.partitions, self.nodes)
        self.stat()

    def scale_down_nodes(self):
        logger.info(f"scaling down nodes")
        self.nodes.pop()
        Manager.balance_partitions(self.partitions, self.nodes)
        self.stat()

    @staticmethod
    def balance_partitions(partitions: Partitions, nodes: list[Node]):
        """
        Given a partitions object, and a list of nodes, balances the 
        partitions evenly amongst the nodes. 
        If a 'Partition' is already assigned to a node, steal it during
        the rebalancing
        """
        parts_per_node = len(partitions) // len(nodes)
        parts = partitions.get_all_partitions()

        logger.info(f"balancing partitions")
        for node in nodes:
            if parts_per_node > 0 and parts:
                i = 0

                while i < parts_per_node and parts:
                    node.steal_partition(parts.pop())
                    i += 1

                # Grab any stragglers from uneven floor division
                while len(parts) != 0 and len(parts) < parts_per_node:
                    node.steal_partition(parts.pop())

    def display_nodes(self):
        for node in self.nodes:
            print(node)


    def print_partition_tree(self):
        self.partitions.print_tree()

    def init_nodes(self, num_nodes: int) -> list[Node]: 
        nodes: list[Node] = []

        for _ in range(num_nodes):
            new_node = Node()
            nodes.append(new_node)

        Manager.balance_partitions(self.partitions, nodes)

        return nodes

    def get_node_by_id(self, id: int) -> Node | None:
        """ 
        Binary search to find node with id
        """
        self.nodes.sort()

        nodes = self.nodes
        len_nodes = len(self.nodes) -1

        l, r = 0, len_nodes

        while l <= r:
            m = ((r - l + 1) // 2) + l

            cur = nodes[m]
            m_id = cur.id

            if id < m_id:
                r = m - 1

            elif id > m_id:
                l = m + 1
            else:
                return cur

        logger.warning(f"no node exists with id {id}")
