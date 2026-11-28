class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = dict()

        for i,n in enumerate(nums):
            indices[n] = i
        for i,n in enumerate(nums):
            temp = target - n
            if temp in indices and indices[temp]!=i:
                return [i,indices[temp]]
