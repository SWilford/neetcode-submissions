class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        top = 0
        bot = rows - 1

        while top <= bot:
            middle = (top + bot) // 2
            if target > matrix[middle][-1]:
                top = middle + 1
            elif target < matrix[middle][0]:
                bot = middle - 1
            else:
                break

        if top > bot:
            return False

        left = 0
        right = cols - 1
        while left <= right:
            m = (left + right) // 2
            if target == matrix[middle][m]:
                return True
            elif target > matrix[middle][m]:
                left = m + 1
            else:
                right = m - 1

        return False
            
