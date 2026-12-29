class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        '''
        Components of a valid tree with undirected edges:
            no cycles
            all connected (no independent nodes)
        
        Can create a mapping of nodes to their neighbors (both directions)
        Use a recursive dfs algorithm to visit each node and check for cycles
            start paths with backtracking from the node, and if a node
            appears that's already been visited, a cycle is detected
        Run dfs on node 0
        Run through every node in the tree; if a node hasn't been visited, that node isn't connected, return false
        '''

        map = {node : [] for node in range(n)}
        for edge in edges:
            n1, n2 = edge[0], edge[1]
            map[n1].append(n2)
            map[n2].append(n1)
        visited = set()

        def dfs(node):
            if map[node] == []:
                return True
            if node in visited:
                return False
            visited.add(node)
            for nbr in map[node]:
                map[nbr].remove(node)
                if not dfs(nbr):
                    return False
            map[node] = []
            return True
        
        if not dfs(0):
            return False
        
        for node in range(n):
            if map[node] != []:
                return False
        
        return True
