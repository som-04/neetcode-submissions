class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        myDict = {}

        for i,n in enumerate(nums):
            if n in myDict:
                return True
            myDict[n] = i
        return False