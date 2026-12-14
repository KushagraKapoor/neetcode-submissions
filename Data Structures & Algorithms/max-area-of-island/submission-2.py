class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dircs=[[-1,0],[1,0],[0,1],[0,-1]]
        rows=len(grid)
        cols=len(grid[0])
        visited=set()
        def dfs(r,c):
            stk=[]
            stk.append((r,c))
            visited.add((r,c))
            area=1
            while stk:
                row,col=stk.pop()

                for dr,dc in dircs:
                    r=dr+row
                    c=dc+col

                    if 0<=r<rows and 0<=c<cols and (r,c) not in visited and grid[r][c]==1:
                        visited.add((r,c))
                        stk.append((r,c))
                        area+=1
                


            return area
        area=0
        max_area=0
        for i in range(rows):
            for j in range(cols):
                if (i,j) not in visited and grid[i][j]==1:
                    area=dfs(i,j)
                max_area=max(area,max_area)
                    

        return max_area
