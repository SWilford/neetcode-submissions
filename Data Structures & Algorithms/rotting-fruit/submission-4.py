class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        q = collections.deque()
        fresh = 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    fresh += 1
                if grid[row][col] == 2:
                    q.append((row, col))

        def infect(row, col):
            nonlocal fresh

            if (row >= 0 and col >= 0 and row < rows and col < cols and grid[row][col] == 1):
                grid[row][col] = 2
                fresh -= 1
                q.append((row, col))

        
        time = 0
        while fresh > 0 and q:
            length = len(q)
            for neighbor in range(length):
                row, col = q.popleft()
                
                infect(row - 1, col)
                infect(row + 1, col)
                infect(row, col - 1)
                infect(row, col + 1)
            time += 1

        if fresh == 0:
            return time
        else:
            return -1
        
           
                