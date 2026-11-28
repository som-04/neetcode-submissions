class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        def binSearch(arr,target):
            l = 0
            r = len(arr)-1
            while l<=r:
                mid = l + (r - l) // 2
                if target<arr[mid]:
                    r = mid-1
                elif target>arr[mid]:
                    l = mid+1
                else:
                    return True
            return False
        n = len(matrix)
        while n:
            b=binSearch(matrix[n-1],target)
            n-=1
            if b:
                return True
        return False