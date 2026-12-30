class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        def testPalindrome(i):
            nonlocal res
            l, r = i, i
            while l >= 0 and r <= len(s) - 1:
                if s[l] != s[r]:
                    break
                res += 1
                l -= 1
                r += 1
            l, r = i, i+1
            while l >= 0 and r <= len(s) - 1:
                if s[l] != s[r]:
                    break
                res += 1
                l -= 1
                r += 1
        
        for i in range(len(s)):
            testPalindrome(i)
        
        return res