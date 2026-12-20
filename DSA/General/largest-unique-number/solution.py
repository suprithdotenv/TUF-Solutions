from collections import Counter

class Solution:
    def largestUniqueNumber(self, nums):
        c = Counter(nums)
        return max((v for v, k in c.items() if k == 1), default=-1)
