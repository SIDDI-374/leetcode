class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        num=sorted(nums)
        return num[-k]
        