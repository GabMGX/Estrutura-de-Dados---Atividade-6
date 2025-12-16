from __future__ import annotations


class Node:
    def __init__(self, value) -> None:
        self.l: None | Node = None
        self.r: None | Node = None
        self.value: int = value
    
    def __lt__(self, other: Node) -> bool:
        if not isinstance(other, Node):
            return NotImplemented
        return self.value < other.value
    
    def __gt__(self, other: Node) -> bool:
        if not isinstance(other, Node):
            return NotImplemented
        return self.value > other.value