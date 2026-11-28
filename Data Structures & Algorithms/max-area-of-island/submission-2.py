class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        direction = [[1,0],[-1,0],[0,1],[0,-1]]
        row, col = len(grid), len(grid[0])
        visit = set()
        def dfs(r,c):
            if( row==r or 
            col ==c or
            r<0 or
            c<0 or
            (r,c) in visit or
            grid[r][c] == 0): return 0
            visit.add((r,c))
            area = 1
            for dr, dc in direction:        
                area += dfs(dr+r,c+dc)
            return area

        area = 0
        for r in range(row):
            for c in range(col):
                area = max(area, dfs(r, c))
        return area