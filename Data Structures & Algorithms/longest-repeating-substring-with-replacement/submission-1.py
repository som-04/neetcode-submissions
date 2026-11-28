class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charcount = {}
        res = 0
        l = 0
        maxf = 0

        for r in range(len(s)):
            charcount[s[r]] = 1 + charcount.get(s[r], 0)
            maxf = max(maxf,charcount[s[r]])
            while (r-l+1) - maxf > k:
                charcount[s[l]] -= 1
                l+=1
            res = max(res, r-l+1)
        return res
        