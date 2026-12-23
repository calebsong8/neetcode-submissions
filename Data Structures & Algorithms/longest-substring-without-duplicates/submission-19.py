class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        map = {}
        l = 0
        for r in range(len(s)):
            if s[r] in map:
                l = max(l, map[s[r]]+1)
            map[s[r]] = r
            res = max(res, r - l + 1)
        
        return res