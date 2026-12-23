class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        charCounts = {}
        
        res = 0
        maxF = 0

        for r in range(len(s)):
            charCounts[s[r]] = 1 + charCounts.get(s[r], 0)
            maxF = max(maxF, charCounts[s[r]])

            while ((r-l+1) - maxF > k):
                charCounts[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        
        return res