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
            print(node.val)
            if node.val in copied:
                return copied[node.val]
            clone = Node()
            clone.val = node.val
            copied[node.val] = clone
            for nbr in node.neighbors:
                if nbr.val in copied:
                    nbrCopy = copied[nbr.val]
                else:
                    nbrCopy = dfs(nbr)

                clone.neighbors.append(nbrCopy)
            return clone
        
        return dfs(node)