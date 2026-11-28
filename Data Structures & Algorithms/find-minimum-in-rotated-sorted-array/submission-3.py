class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        l = 0
        r = len(nums)-1

        res = nums[0]

        while l<=r:
            # are we in the left sorted portion or the right?
            # if this condition is true then the mid is in the left sorted array.
            if nums[r] > nums[l]:
                res = min(res,nums[l])
                break
           
            mid = (l+r)// 2
            res = min(res,nums[mid])
            if nums[mid] >= nums[l]:
                l = mid+1
            else:
                r = mid-1
        return res