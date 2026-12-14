class Solution:
    def largestOverlap(self, img1: list[list[int]], img2: list[list[int]]) -> int:
        ones1 = []
        ones2 = []

        n = len(img1)

        for i in range(n):
            for j in range(n):
                if img1[i][j] == 1:
                    ones1.append((i, j))

                if img2[i][j] == 1:
                    ones2.append((i, j))

        shifts = {}

        for r1, c1 in ones1:
            for r2, c2 in ones2:

                dx = r2 - r1
                dy = c2 - c1
                shift = (dx, dy)
                shifts[shift] = shifts.get(shift, 0) + 1
        return max(shifts.values(), default=0)