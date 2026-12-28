class Solution:
    def solve(self, board: List[List[str]]) -> None:
        def capture(i,j):
            if i<0 or j<0 or i==len(board) or j==len(board[0]) or board[i][j]!= "O":
                return
            
            board[i][j] = 'T'
            capture(i+1,j)
            capture(i-1,j)
            capture(i,j-1)
            capture(i,j+1)

        
        for r in range(len(board)):
            if board[r][0] == "O":
                capture(r,0)
            if  board[r][len(board[0])-1] == "O":
                capture(r,len(board[0])-1)

        for c in range(len(board[0])):
            if board[0][c] == "O": 
                capture(0,c)
            if board[len(board)-1][c] == "O":
                capture(len(board)-1,c)

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"