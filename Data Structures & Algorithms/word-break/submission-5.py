class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {len(s) : True}

        def dfs(i):
            if i in memo:
                return memo[i]

            for word in wordDict:
                lenWord = len(word)
                if (i+lenWord <= len(s) and word == s[i:i+lenWord]):
                    if dfs(i+lenWord):
                        memo[i] = True
                        return True
            memo[i] = False
            return False

        return dfs(0)