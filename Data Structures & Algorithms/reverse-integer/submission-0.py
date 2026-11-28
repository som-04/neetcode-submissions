class Solution:
    def reverse(self, x: int) -> int:
        is_negative = False

        if x < 0:
            is_negative = True
            x *= -1
        d = 0
        while x:
            d = (d*10)+x%10
            x //= 10
        if d > 2 ** 31 - 1:
            return 0
        
        return d * -1 if is_negative else d