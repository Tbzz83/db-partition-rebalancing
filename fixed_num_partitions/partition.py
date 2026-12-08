from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .node import Node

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
