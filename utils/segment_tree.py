"""
https://www.geeksforgeeks.org/dsa/segment-tree-data-structure/

We need our nodes of the segment tree to store a range [start,end].

We could take all the values from [start,end] and use those values in
a list to construct the segment tree, however that would require an input
of all the keys instead of the desired leaf node key ranges. It would also produce 
a key with a number of leaf nodes that isn't known to the caller. The caller
may want a specific number of leaf nodes guaranteed.

So what we do instead, is pair up those desired range of leaf node key ranges
into a list of tuples:
[(1,4), (5,10) ... ]

and use that list to construct the segment tree, since we can still sort this 
list. This allows us to pass in a list of desired leaf nodes and get a tree
that we can still efficiently query that will have a guarunteed known number
of leaf nodes to the caller.
"""

import collections
from typing import Any


class TreeNode:
    def __init__(self, start, end) -> None:
        if start > end:
            raise Exception(f"start {start} must be less than end {end}")
        self.start: int = start
        self.end: int = end
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None
        self.leaf = False
        self.data: Any | None = None

    def __repr__(self) -> str:
        return f"[{self.start}, {self.end}]"

    def __lt__(self, other: "TreeNode") -> bool:
        if not isinstance(other, TreeNode):
            return NotImplemented

        return (self.start, self.end) <= (other.start, other.end)

class SegmentTree:
    def __init__(self, nodes: list[tuple[int,int]]) -> None:
        root, num_nodes, num_leaves = SegmentTree.build_tree(nodes)
        self.num_leaves: int = num_leaves
        self.num_nodes: int = num_nodes
        self.root: TreeNode = root

    def print_tree(self):
        cur = self.root

        q = collections.deque([])
        q.append(cur)

        while q:
            q_len = len(q)
            for _ in range(0, q_len):
                node = q.popleft()
                print(node, end="")
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            print()

    def get_node(self, k: int) -> TreeNode | None:
        """
        Given a key 'k', find the 'deepest' node in the 
        tree where: node.start <= k <= node.end
        """
        cur = self.root

        if k < cur.start or k > cur.end:
            return None

        def find(k: int, node: TreeNode) -> TreeNode:
            if not node.left and not node.right:
                return node

            if node.left:
                if k <= node.left.end:
                    return find(k,node.left)
            if node.right:
                if k >= node.right.start:
                    return find(k,node.right)

            raise Exception(f"Error looking for k {k}")

        return find(k,cur)


    def get_leaves(self) -> list[TreeNode]:
        """
        Iterates through all nodes in the tree
        returns the leaf nodes in a list by default if they exist
        """
        res = []

        def recurse(cur: TreeNode | None):
            if not cur:
                return 

            if cur.leaf:
                res.append(cur)

            recurse(cur.left)
            recurse(cur.right)

        recurse(self.root)
        return res

    @staticmethod
    def build_tree(nodes: list[tuple[int,int]]) -> tuple[TreeNode,int,int]:
        """
        Builds a tree given a list of tuple nodes. 
        Returns root of the tree, number of nodes in the tree,
        and number of leaves of the tree
        """
        nodes.sort()
        num_nodes = 0
        num_leaves = 0

        root = TreeNode(nodes[0][0], nodes[len(nodes)-1][1])
        num_nodes += 1

        def recurse(l,r,node: TreeNode):

            if l == r:
                node.leaf = True
                nonlocal num_leaves
                num_leaves += 1
                return

            m = ((((r - l) + 1)//2)-1)+l
            left = TreeNode(nodes[l][0], nodes[m][1])
            right = TreeNode(nodes[m+1][0], nodes[r][1])
            nonlocal num_nodes
            num_nodes += 2

            recurse(l,m,left)
            recurse(m+1,r,right)

            node.left = left
            node.right = right

        recurse(0,len(nodes)-1,root)
        return root, num_nodes, num_leaves

def main():
    nodes = [
        (0,1),
        (2,3),
        (4,5),
        (6,7),
        (8,9),
        (10,11),
        (12,100),
    ]

    tree = SegmentTree(nodes)
    print(tree.get_node(23))

if __name__ == "__main__":
    main()
