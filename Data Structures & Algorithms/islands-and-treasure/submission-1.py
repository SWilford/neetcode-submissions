class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        q = collections.deque()

        def addToQueue(r, c):
            if (r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in visited or grid[r][c] == -1):
                return
            visited.add((r, c))
            q.append([r, c])
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append([r, c])
                    visited.add((r, c))
        
        dist = 0
        while q:
            for i in range(len(q)):
                row, col = q.popleft()
                grid[row][col] = dist
                addToQueue(row - 1, col)
                addToQueue(row + 1, col)
                addToQueue(row, col - 1)
                addToQueue(row, col + 1)
            dist += 1


