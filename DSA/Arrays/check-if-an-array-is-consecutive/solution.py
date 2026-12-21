class Solution:
    def isConsecutive(self, nums):
        n = len(nums)
        s = set(nums)
        return len(s) == n and max(nums) - min(nums) == n - 1
