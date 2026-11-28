class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:        
        lp, rp = 0, len(numbers)-1

        while lp < rp:
            temp = numbers[lp] + numbers[rp]
            if temp > target:
                rp -= 1

            elif temp < target:
                lp += 1
            
            else:
                return [lp+1, rp+1]
        