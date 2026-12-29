class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        '''
        Need to find the number of islands visited, so when you touch down
        on an island for the first time you need to mark the rest of the island as
        visited to avoid double counting

        Define a dfs helper function that marks the entire island as visited after you hit it for the first time

        Afterwards, iterate through every index of the grid, if the val == 1 then
        increment res by 1 and run dfs, then continue on
        '''
        ROWS, COLS = len(grid), len(grid[0])
        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] != "1":
                return
            grid[r][c] = "!"
            dfs(r, c+1)
            dfs(r, c-1)
            dfs(r+1, c)
            dfs(r-1, c)
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    res += 1
                    dfs(r, c)
        return res

        