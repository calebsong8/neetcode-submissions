class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''
        binary search for the right row, then binary search for the right column
        - log m + log n

        search for target row val
        - if target is between matrix[mid][0] and matrix[mid+1][0] then target is in that row
        edge case : target outside of matrix
        '''

        l, r = 0, len(matrix) - 1
        colVal = len(matrix[0]) - 1
        row = 0

        if target < matrix[0][0] or target > matrix[r][colVal]:
            return False

        while l <= r:
            mid = (l + r) // 2
            if matrix[mid][0] <= target <= matrix[mid][colVal]:
                row = mid
            if target > matrix[mid][colVal]:
                l = mid + 1
            else:
                r = mid - 1
        
        l, r = 0, colVal

        while l <= r:
            mid = (l + r) // 2
            if matrix[row][mid] == target:
                return True
            if matrix[row][mid] > target:
                r = mid - 1
            else:
                l = mid + 1
        
        return False


