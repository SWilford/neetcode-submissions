class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])

        def dfs(row, col):
            if (row < 0 or col < 0 or row >= rows or col >= cols or grid[row][col] == 0):
                return 0

            grid[row][col] = 0
            up = dfs(row - 1, col)
            down = dfs(row + 1, col)
            left = dfs(row, col - 1)
            right = dfs(row, col + 1)
            return (1 + up + down + left + right)



        maxArea = 0

        for row in range(rows):
            for col in range(cols):
                    maxArea = max(maxArea, dfs(row, col))

        return maxArea