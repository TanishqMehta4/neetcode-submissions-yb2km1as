class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        dist = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q.append((i,j))
        directions = [(1,0),(-1,0),(0,-1),(0,1)]
        while q:
            dist += 1
            for _ in range(len(q)):
                r,c = q.popleft()
                
                for dr,dc in directions:
                    row = r+dr
                    col = c+dc
                    if row<0 or row>=len(grid) or col<0 or col>= len(grid[0]) or grid[row][col] != 2147483647:
                        continue
            
                    grid[row][col] = dist
                    q.append((row,col))
                
            

