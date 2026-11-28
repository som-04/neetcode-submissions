class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s)!=len(t):
            return False

        dictionary_s, dictionary_t = dict(), dict()
        # s and t have same length
        for i in range(len(s)):
            dictionary_s[s[i]] = 1 + dictionary_s.get(s[i],0)
            dictionary_t[t[i]] = 1 + dictionary_t.get(t[i],0)
        return dictionary_s==dictionary_t