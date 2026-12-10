class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        rows = len(heights)
        cols = len(heights[0])
        atlantic = set()
        pacific = set()

        def dfs(row, col, visited, prevHeight):
            if (row < 0 or col < 0 or row >= rows or col >= cols or (row, col) in visited or heights[row][col] < prevHeight):
                return

            visited.add((row, col))
            prevHeight = heights[row][col]
            dfs(row - 1, col, visited, prevHeight)
            dfs(row + 1, col, visited, prevHeight)
            dfs(row, col - 1, visited, prevHeight)
            dfs(row, col + 1, visited, prevHeight)

        
        for row in range(rows):
            dfs(row, 0, pacific, heights[row][0])
            dfs(row, cols - 1, atlantic, heights[row][-1])
        
        for col in range(cols):
            dfs(0, col, pacific, heights[0][col])
            dfs(rows - 1, col, atlantic, heights[-1][col])
        
        valid = []
        for row in range(rows):
            for col in range(cols):
                if (row, col) in pacific and (row, col) in atlantic:
                    valid.append([row, col])

        return valid