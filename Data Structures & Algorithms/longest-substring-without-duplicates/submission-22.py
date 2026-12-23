class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        Once a duplicate is found, keep iterating left pointer until duplicate
        is no longer in the substring

        pwwkew
        
        l = 3
        r = 5
        stor = wke
        maxLen = 2
        currLen = 3
        '''
        stor = set()
        maxLen = 0
        currLen = 0
        l = 0

        for r, c in enumerate(s):
            if c not in stor:
                stor.add(c)
                currLen += 1
                maxLen = max(currLen, maxLen)
            else:
                maxLen = max(currLen, maxLen)
                while s[l] != c:
                    stor.remove(s[l])
                    l += 1
                    currLen -= 1
                l += 1
        
        maxLen = max(currLen, maxLen)
        return maxLen

                
        
        