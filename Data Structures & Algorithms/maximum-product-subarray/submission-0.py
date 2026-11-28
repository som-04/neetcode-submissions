class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mxp = nums[0]
        cmn, cmx = 1,1
        for num in nums:
            tmp = cmx * num
            cmx = max(num*cmx, num*cmn, num)
            cmn = min(tmp,num*cmn, num)
            mxp = max(mxp, cmx)
        return mxp