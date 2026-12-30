class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {}
        def dfs(l, r):
            if r > len(s):
                return True
            if (l, r) in cache:
                return cache[(l,r)]
            if s[l:r] in wordDict:
                res = dfs(l, r+1) or dfs(r, r+1)
            else:
                if r == len(s):
                    return False
                res = dfs(l, r+1)
            cache[(l, r)] = res
            return res
        return dfs(0,0)