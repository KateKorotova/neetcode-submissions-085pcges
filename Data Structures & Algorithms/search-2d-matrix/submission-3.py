class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        l, r = 0, ROWS*COLS - 1
        while l <= r:
            mid = (r+l) // 2
            mid_r = mid // COLS
            mid_c = mid % COLS
            val = matrix[mid_r][mid_c]
            if val == target:
                return True
            if val > target:
                r = mid - 1
            if val < target:
                l = mid + 1
        return False