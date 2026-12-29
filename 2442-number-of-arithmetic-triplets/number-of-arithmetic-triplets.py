class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        count = 0
        s = list(nums)
        n = len(nums)
        for i in range(n):
            if nums[i] + diff in s and nums[i] + 2 * diff in s:
                count += 1
        return count        