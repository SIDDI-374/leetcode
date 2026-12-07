class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        count = 0
        n = len(hamsters)
        for i in range(n):
            if hamsters[i] != "H":
                continue
            if i > 0 and hamsters[i - 1] == "B":
                continue
            if i + 1 < n and hamsters[i + 1] == ".":
                hamsters[i + 1] = "B"
                count += 1
            elif i - 1 >= 0 and hamsters[i - 1] == ".":
                hamsters[i - 1] = "B"
                count += 1
            else:
                return -1

        return count
