class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        
        def dfs(i,j,ocean,waterlevel):
            if i<0 or j<0 or i>= len(heights) or j>= len(heights[0]) or (i,j) in ocean or heights[i][j] < waterlevel:
                return
            ocean.add((i,j))
            dfs(i+1,j,ocean,heights[i][j])
            dfs(i-1,j,ocean,heights[i][j])
            dfs(i,j+1,ocean,heights[i][j])
            dfs(i,j-1,ocean,heights[i][j])


        
        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if (0,j) not in pacific:
                    dfs(0,j,pacific,heights[i][j]) 
                if (i,0) not in pacific:
                    dfs(i,0,pacific,heights[i][j]) 
                if (len(heights)-1,j) not in atlantic:
                    dfs(len(heights)-1,j,atlantic,heights[i][j]) 
                if (i,len(heights[0])-1) not in atlantic:
                    dfs(i,len(heights[0])-1,atlantic,heights[i][j])
        res = []
        for i,j in pacific:
            if (i,j) in atlantic:
                res.append([i,j])

        return res