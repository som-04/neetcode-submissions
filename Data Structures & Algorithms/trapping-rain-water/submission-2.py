class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) == 0: return 0
        
        l = 0
        r = len(height)-1
        maxL = height[0]
        maxR = height[r]
        res = 0
        while l<r:
            if height[l] <= height[r]:
                l+=1 
                maxL = max(maxL,height[l])
                res+=maxL-height[l]
            if height[l] > height[r]:
                r-=1
                maxR = max(maxR,height[r])
                res+=maxR-height[r]
        return res
