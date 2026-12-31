class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0]
        for i in range(1, n+1):
            num = i
            curr = 0
            while num != 0:
                curr += 1 if (num & 1) else 0
                num >>= 1
            res.append(curr)
        return res