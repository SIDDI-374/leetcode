class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        r = n - 1
        maxwater = 0
        while l < r:
            width = r - l
            total_height = min(height[l], height[r])
            currwater = width * total_height
            maxwater = max(maxwater, currwater)
            l, r = (l + 1, r) if height[l] < height[r] else (l, r - 1)
        return maxwater