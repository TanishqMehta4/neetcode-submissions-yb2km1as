class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen_row = defaultdict(set)
        seen_col = defaultdict(set)
        seen_grid = defaultdict(set)

        for r in range(len(board)): 
            for c in range(len(board)):
                if board[r][c] == ".":
                    continue
                if (board[r][c] in seen_row[r] or board[r][c] in seen_col[c] or board[r][c] in seen_grid[(r//3,c//3)]):
                    return False

                
                seen_row[r].add(board[r][c])
                seen_col[c].add(board[r][c])
                seen_grid[(r//3,c//3)].add(board[r][c])
        return True