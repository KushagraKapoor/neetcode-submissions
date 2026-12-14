class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visit=set()
        rows=len(grid)
        cols=len(grid[0])
        directions=[[0,1],[1,0],[-1,0],[0,-1]]
        max_area=0
        islands=0
        def bfs(r,c):
            area=1
            queue=[]
            queue.append((r,c))
            visit.add((r,c))
            while queue:
                row,col=queue.pop(0)
                for dr,dc in directions:
                    r=row+dr
                    c=col+dc

                    if (r in range(rows) and c in range(cols) and (r,c) not in visit and grid[r][c]==1):
                        queue.append((r,c))
                        visit.add((r,c))
                        area+=1


            return area
        


        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==1 and (i,j) not in visit:
                   temp=bfs(i,j)
                   max_area=max(temp,max_area)

        

        return max_area


                    
                    

            