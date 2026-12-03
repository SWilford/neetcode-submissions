class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = collections.deque()
        fresh = 0
        time = 0

        for row in range(len(grid)):
            for col in range (len(grid[0])):
                if grid[row][col] == 1:
                    fresh += 1
                if grid[row][col] == 2:
                    q.append((row, col))

        def spread(row, col):
            nonlocal fresh

            if(row >= 0 and col >= 0 and row < len(grid) and col < len(grid[0]) and grid[row][col] == 1):
                grid[row][col] = 2
                q.append((row, col))
                fresh -= 1
        
        while fresh > 0 and q:
            length = len(q)
            for i in range(length):
                row, col = q.popleft()

                spread(row - 1, col)
                spread(row + 1, col)
                spread(row, col - 1)
                spread(row, col + 1)

            time += 1

        if fresh == 0:
            return time
        else:
            return -1


            
