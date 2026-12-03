class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        q = collections.deque()

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    visited.add((row, col))
                    q.append([row, col])

        def bfs(row, col):
            if (row < 0 or col < 0 or row >= rows or col >= cols or (row, col) in visited or grid[row][col] == -1 ):
                return
            
            visited.add((row, col))
            q.append([row, col])

        dist = 0
        while q:
            length = len(q)
            for neighbor in range(length):
                row, col = q.popleft()
                grid[row][col] = dist
                bfs(row - 1, col)
                bfs(row + 1, col)
                bfs(row, col - 1)
                bfs(row, col + 1)
            dist += 1