class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dirc=[[-1,0],[0,-1],[1,0],[0,1]]
        rows=len(grid)
        cols=len(grid[0])
        visited=set()
        count=0
        max_area=0
        def bfs(r,c):
            queue=[]
            queue.append((r,c))
            visited.add((r,c))
            ct=1
            while queue:
                row,col=queue.pop(0)
                for dr,dc in dirc:
                    r=dr+row
                    c=dc+col
                    if 0<=r<rows and 0<=c<cols and (r,c) not in visited and grid[r][c]==1:
                        queue.append((r,c))
                        visited.add((r,c))
                        ct+=1

            
            return ct
                    


        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==1 and (i,j) not in visited:
                    c=bfs(i,j)
                    max_area=max(max_area,c)

        return max_area
        



