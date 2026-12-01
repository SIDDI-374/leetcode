class Solution:
    def romanToInt(self, s: str) -> int:
        dict = {'I': 1,'V': 5,'X': 10,'L': 50,'C': 100,'D': 500,'M': 1000}
        total = 0
        for i in range(len(s)):
            curr_val = dict[s[i]]
            nxt_val = dict[s[i + 1]] if i + 1 < len(s) else 0

            if curr_val < nxt_val:
                total -= curr_val
            else:
                total += curr_val

        return total              