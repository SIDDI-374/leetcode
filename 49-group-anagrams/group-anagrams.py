class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = {}
        for c in strs:
            freq = [0]*256
            for x in c:
                freq[ord(x)-ord('a')] += 1
            key = "".join(str(freq))
            if key not in d:
                d[key] = []
            d[key].append(c)
        return list(d.values())            

        