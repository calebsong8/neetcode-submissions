class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = res = 0
        mask = 0xFFFFFFFF

        for i in range(32):
            aBit = (a >> i) & 1
            bBit = (b >> i) & 1
            sum = aBit ^ bBit ^ carry
            carry = (aBit & bBit) | (carry & (aBit ^ bBit))
            if sum:
                res |= (1 << i)
             
        if res > 0x7FFFFFFF:
            res = ~(res ^ mask)
        
        return res