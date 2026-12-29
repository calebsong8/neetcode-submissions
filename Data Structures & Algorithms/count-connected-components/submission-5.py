class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        map = {node : [] for node in range(n)}

        for edge in edges:
            n1, n2 = edge[0], edge[1]
            map[n1].append(n2)
            map[n2].append(n1)
        
        visited = [False] * n

        def dfs(node):
            if visited[node] != True:
                visited[node] = True
                for nbr in map[node]:
                    dfs(nbr)
        
        res = 0

        for node in range(n):
            if visited[node] != True:
                res += 1
                dfs(node)
        
        return res