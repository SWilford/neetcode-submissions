class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        duplicates = set()

        for row in range(9):
            duplicates.clear()
            for col in range(9):
                val = board[row][col]
                if val != ".":
                    if val in duplicates:
                        return False
                    duplicates.add(val)

        for col in range(9):
            duplicates.clear()
            for row in range(9):
                val = board[row][col]
                if val != ".":
                    if val in duplicates:
                        return False
                    duplicates.add(val)

        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                duplicates.clear()
                for row in range(box_row, box_row + 3):
                    for col in range(box_col, box_col + 3):
                        val = board[row][col]
                        if val != ".":
                            if val in duplicates:
                                return False
                            duplicates.add(val)

        return True