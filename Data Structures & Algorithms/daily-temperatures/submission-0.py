class Solution:
    def dailyTemperatures(self, t: List[int]) -> List[int]:
        # maintain var count to count the days
        res = [0]*len(t)
        stack = [] # [temp,index]
        for i,t in enumerate(t):
            while stack and t>stack[-1][0]:
                temp, index = stack.pop()
                res[index] = (i-index)
            stack.append([t,i])
        return res  

