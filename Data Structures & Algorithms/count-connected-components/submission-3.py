class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        '''
            Can create a mapping of nodes to their neighbors
            Def a dfs algorithm that runs through and processes
            each node, stopping when all connected components are processed
            or a cycle is detected
            Go through each node, if the node hasn't been visited, run dfs on it
            and increment the return counter by one
            We can track if a node has been visited by emptying its list of
            neighbors in the mapping as we process each one
            Single nodes in the graph with an empty list don't form a connected
            component, so we can skip those
        '''

        map = {node : [] for node in range(n)}

        for edge in edges:
            n1, n2 = edge[0], edge[1]
            map[n1].append(n2)
            map[n2].append(n1)
        
        visited = set()
        
        def dfs(node):
            if map[node] == []:
                map[node] = [-1]
                return
            if node in visited:
                return
            for nbr in map[node]:
                map[nbr].remove(node)
                visited.add(node)
                dfs(nbr)
            map[node] = [-1]
            return
        
        res = 0
        for node in range(n):
            if map[node] == []:
                res += 1
            else:
                if map[node] != [-1]:
                    res += 1
                    dfs(node)
                    
        return res