class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * m

        for i in range(n-1):
            nrow = [1]*m
            for j in range(m-2,-1,-1):
                nrow[j] = nrow[j+1]+row[j]
            row = nrow
        return row[0]