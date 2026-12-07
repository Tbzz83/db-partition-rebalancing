from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from fixed_num_partitions import Partition

class Node:
    id = 0
    def __init__(self) -> None:
        self.partitions: set[Partition] = set()
        self.num_partitions: int = 0
        self.id = Node.id
        Node.id += 1

    def __repr__(self) -> str:
        return f"(id: {self.id}, partitions: {self.num_partitions})"

    def __lt__(self, other: "Node"):
        if not isinstance(other, Node):
            return NotImplemented

        return self.id < other.id

    def add_partition(self, part: Partition):
        """
        Idempotent method that adds a partition to this node, 
        and sets the owning node of that partition to self
        """
        self.partitions.add(part)
        self.num_partitions = len(self.partitions)
        part.node = self

    def remove_partition(self, part: Partition):
        """
        Idempotent method that removes a partition from this node, 
        and removes the owning node of that partition
        """
        self.partitions.remove(part)
        self.num_partitions = len(self.partitions)
        part.node = None

    def steal_partition(self, part: Partition):
        """
        Idempotent method that steals a partition from its owning
        node and assigns it to this node
        """
        other = part.node

        if other:
            other.remove_partition(part)

        self.add_partition(part)
