class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        two pointer
        lower all vals and skip non alphanumeric characters
        check if equal
        '''
        l, r = 0, len(s) - 1
        while l < r:
            while s[l].isalnum() == False and l < r:
                l += 1
            while s[r].isalnum() == False and r > l:
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        
        return True