class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            freq = {}
            for val in row:
                if val == ".":
                    continue

                if(freq.get(val, 0)):
                    return False
                else:
                    freq[val] = 1
        
        for col in range(len(board[0])):
            freq = {}
            for row in range(len(board)):
                if board[row][col] == ".":
                    continue

                if(freq.get(board[row][col], 0)):
                    return False
                else:
                    freq[board[row][col]] = 1
        
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                seen = set()

                for row in range(box_row, box_row + 3):
                    for col in range(box_col, box_col + 3):
                        val = board[row][col]

                        if val == ".":
                            continue
                        if val in seen:
                            return False

                        seen.add(val)

        return True