class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        elemS = [0] * 26
        elemT = [0] * 26

        for i in range(len(s)):
            elemS[ord(s[i])-ord('a')] += 1
            elemT[ord(t[i])-ord('a')] += 1
        
        if elemS == elemT:
            return True
        
        return False
