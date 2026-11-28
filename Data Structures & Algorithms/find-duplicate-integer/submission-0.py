class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        d = {}
        for num in nums:
            d[num]  = 1+d.get(num, 0)
        print(d)
        return max(d, key=d.get)
        