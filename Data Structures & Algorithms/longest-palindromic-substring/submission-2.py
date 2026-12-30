class Solution:
    def longestPalindrome(self, s: str) -> str:
        '''
        Two cases: substring is even and the substring is odd
        if substring is even: start from indices i and i+1
        if substring is odd: start from indices i-1 and i+1

        Define a helper to check the longest possible substring from a diff character
        and run it on each character of the string

        Keep track of the longest substring being formed
        '''
        res = [0, 0]
        def palindromeCheck(l, r):
            nonlocal res
            while l >= 0 and r <= len(s) - 1:
                if s[l] != s[r]:
                    break
                l -= 1
                r += 1
            if r - l - 1 > res[1] - res[0] + 1:
                res = [l+1, r-1]
        
        for i in range(len(s)-1):
            palindromeCheck(i, i+1)
            if i != len(s) - 2:
                palindromeCheck(i, i+2)
        
        print(res)
        
        return s[res[0]:res[1]+1]
        
