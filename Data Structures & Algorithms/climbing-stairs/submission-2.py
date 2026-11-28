class Solution:
    def climbStairs(self, n: int) -> int:
        

        one, two = 1, 0
        for i in range(n):
            three = one + two
            two = one
            one = three
        return one 