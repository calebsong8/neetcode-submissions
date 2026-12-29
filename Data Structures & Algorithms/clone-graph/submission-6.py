"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        '''
            Have to produce a clone of every node in the graph, add clones of all its
            neighbors, then explore those values and continue on

            Can perform dfs on each node, and add its neighbors to the stack

            To prevent repeating dfs on already copied nodes, we can have a cache
            to store previously copied nodes
        '''
        if not node:
            return None
        copied = {}
        stack = []
        stack.append(node)

        while stack:
            curr = stack.pop()
            if curr not in copied:
                copied[curr] = Node(val = curr.val)
            
            for nbr in curr.neighbors:
                if nbr not in copied:
                    copied[nbr] = Node(val = nbr.val)
                    stack.append(nbr)
                copied[curr].neighbors.append(copied[nbr])
        
        return copied[node]
                    
                
        
