class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        dups = set()

        for r in range(9):
            dups.clear()
            for c in range(9):
                val = board[r][c]
                if val != ".":
                    if val in dups:
                        return False
                    dups.add(val)

        for c in range(9):
            dups.clear()
            for r in range(9):
                val = board[r][c]
                if val != ".":
                    if val in dups:
                        return False
                    dups.add(val)
        
        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                dups.clear()
                for r in range(box_r, box_r + 3):
                    for c in range(box_c, box_c + 3):
                        val = board[r][c]
                        if val != ".":
                            if val in dups:
                                return False
                            dups.add(val)
        
        return True