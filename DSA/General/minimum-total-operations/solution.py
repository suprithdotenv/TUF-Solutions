class Solution:
    def minOperations(self, nums):
        # Each prefix operation changes exactly one adjacent difference,
        # so count the adjacent pairs that differ
        return sum(1 for i in range(1, len(nums)) if nums[i] != nums[i - 1])
