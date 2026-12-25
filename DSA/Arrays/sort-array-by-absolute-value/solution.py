class Solution:
    def sortByAbsoluteValue(self, nums: list) -> list:
        return sorted(nums, key=lambda x: (abs(x), x))
