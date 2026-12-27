class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        '''
        We can use backtracking to explore all options
        Start at 0, 0, an empty string, and a board

        In dfs: check if string matches, if so return true
        - Two scenarios: a char is added to the current string or a new string is
            started from that char
        - once a string is visited, change the string in the board to a symbol like !
        - Have a global variable on whehter its possible or not
        '''
        ROWS, COLS = len(board), len(board[0])
        def dfs(r, c, i):
            if i == len(word):
                return True
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or board[r][c] == "!" or board[r][c] != word[i]:
                return False
            board[r][c] = "!"
            res = (dfs(r+1, c, i+1) or 
                dfs(r-1, c, i+1) or 
                dfs(r, c+1, i+1) or 
                dfs(r, c-1, i+1))
            board[r][c] = word[i]
            return res
        
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
        
        return False