class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ret = defaultdict(list)

        for str in strs:
            key = [0]*26
            for c in str:
                key[ord(c)-ord('a')] += 1
            ret[tuple(key)].append(str)
        
        return list(ret.values())
        
        