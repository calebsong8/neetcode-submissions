class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        '''
        Three things to check:
            valid row
            valid col
            valid 3 x 3 box
        Method to check:
            before every check, can initialize an empty set, add number elements to
            it, and return False if an already seen digit comes up again
        '''
        rowSet = set()
        colSet = set()
        boxSet = set()

        for r in range(9):
            rowSet.clear()
            for c in range(9):
                if board[r][c] in rowSet:
                    return False
                if board[r][c] in "123456789":
                    rowSet.add(board[r][c])
        
        for c in range(9):
            colSet.clear()
            for r in range(9):
                if board[r][c] in colSet:
                    return False
                if board[r][c] in "123456789":
                    colSet.add(board[r][c])

        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                boxSet.clear()
                for i in range(3):
                    for j in range(3):
                        if board[r+i][c+j] in boxSet:
                            return False
                        if board[r+i][c+j] in "123456789":
                            boxSet.add(board[r+i][c+j])
        
        return True