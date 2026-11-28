class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashSet = set()

        for i in nums:
            hashSet.add(i)
        return len(hashSet) != len(nums)