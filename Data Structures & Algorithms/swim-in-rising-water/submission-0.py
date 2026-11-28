class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        n = len(grid)
        minheap = [[grid[0][0],0,0]] # (time/max-height,r,c)
        visit = set((0,0))
        
        while minheap:
            time, row, col = heapq.heappop(minheap)
            if row == n-1 and col == n-1:
                return time
            for dr, dc in directions:
                nbr_row, nbr_col = row+dr, col+dc
                if (
                    nbr_row<0 or nbr_col<0 or 
                    nbr_row == n or nbr_col == n or 
                    (nbr_row,nbr_col) in visit
                    ): continue
                visit.add((nbr_row,nbr_col))
                heapq.heappush(minheap, [max(time, grid[nbr_row][nbr_col]),nbr_row,nbr_col])      
                  


        
