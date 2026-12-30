class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        '''
        Two options: down and to the right
        Sum the number of possibilities from both options
        Can define dfs(r, c) that returns the num paths from square [r][c] to the end
        Have a cache that returns the number of paths from [r][c]
        '''
        cache = [[-1]*n for _ in range(m)]

        def dfs(r, c):
            if r == m-1 and c == n-1:
                return 1
            if r == m or c == n:
                return 0
            if cache[r][c] != -1:
                return cache[r][c]
            cache[r][c] = dfs(r+1, c) + dfs(r, c+1)
            return cache[r][c]
        
        return dfs(0, 0)
            
