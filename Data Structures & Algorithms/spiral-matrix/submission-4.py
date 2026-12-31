class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        '''
        something to do with boundaries
        start, end
        progress to right, then set start = start+i and keep end the same
        progress down, then set start = 

        four directions: right down left up
        each time rotate around outer loops and set new start to be first inner loop value on the diagonal
        l, r boundaries
        while l < r
        start, end = l, r
        right: go from l up to r in row
        down: l + 1 up to r in col
        left: r - 1 down to l in row
        up: r - 1 down to l + 1 in col
        '''

        res = []

        l, r = 0, len(matrix[0])
        t, d = 0, len(matrix)

        while l < r and t < d:
            # right
            for i in range(l, r):
                res.append(matrix[t][i])
            t += 1
            # down
            for i in range(t, d):
                res.append(matrix[i][r-1])
            r -= 1
            if not (t < d and l < r):
                break
            # left
            for i in range(r - 1, l - 1, -1):
                res.append(matrix[d-1][i])
            d -= 1
            # up
            for i in range(d - 1, t - 1, -1):
                res.append(matrix[i][l])
            l += 1
        
        return res