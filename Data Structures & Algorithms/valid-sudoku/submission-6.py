class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        cols = {}
        for col in range(9):
            cols[col] = set()

        rows = {}
        for row in range(9):
            rows[row] = set()

        sqrs = {}
        for sqr in range(9):
            sqrs[sqr] = set()

        for row in range(9):
            for col in range(9):
                val = board[row][col]
                if val == ".":
                    continue
                if (val in rows[row] or val in cols[col] or val in sqrs[(row // 3) * 3 + (col // 3)]):
                    return False

                cols[col].add(val)
                rows[row].add(val)
                sqrs[(row // 3) * 3 + (col // 3)].add(val)

        return True
        
