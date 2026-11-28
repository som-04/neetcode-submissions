class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        stack = []
        res = 0
        for i in range(n):
            start = i
            while stack and stack[-1][0] > heights[i]:
                ht, idx = stack.pop()
                res = max(res, ht * (i-idx))
                start = idx   
            stack.append([heights[i],start])

        for h,i in stack:
            res = max(res, h * (len(heights)-i))
        return res
            
