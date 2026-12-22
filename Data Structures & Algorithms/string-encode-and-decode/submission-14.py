class Solution:

    def encode(self, strs: List[str]) -> str:
        ret = []
        for s in strs:
            ret.append("#"+str(len(s))+"#")
            ret.append(s)
        return "".join(ret)
    
    def decode(self, s: str) -> List[str]:
        ret = []
        i = 0
        while i < len(s):
            if s[i] == "#":
                count = 0
                j = i+1
                while s[j] != '#':
                    count += 1
                    j += 1
                print(j)
                ret.append(s[i+2+count:i+2+count+int(s[i+1:i+1+count])])
                i = i+3+int(s[i+1:i+1+count])
            else:
                i+=1
        return ret