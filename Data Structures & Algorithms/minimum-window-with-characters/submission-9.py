class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        
        curr, exp = {}, {}
        have, need = 0, len(set(t))
        res, resLen = [-1, -1], float('inf')
        l = 0

        for c in t:
            exp[c] = 1 + exp.get(c, 0)

        for r, c in enumerate(s):
            curr[c] = 1 + curr.get(c, 0)
            if c in t and curr[c] == exp[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resLen:
                    resLen = r - l + 1
                    res = [l, r]
                
                curr[s[l]] -= 1
                if s[l] in t and curr[s[l]] < exp[s[l]]:
                    have -= 1
                l += 1
            
        l, r = res

        return s[l:r+1] if resLen != float('inf') else ""
