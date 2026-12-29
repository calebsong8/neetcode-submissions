"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        copied = {}

        def dfs(node):
            if not node:
                return None
            if node in copied:
                return copied[node]
            clone = Node()
            clone.val = node.val
            copied[node] = clone
            for nbr in node.neighbors:
                clone.neighbors.append(dfs(nbr))
            return clone
        
        return dfs(node)