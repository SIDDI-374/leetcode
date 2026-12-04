class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for i in range(n:=len(s)):
            if s[i] == s[n - i - 1]: return i
        return -1    
