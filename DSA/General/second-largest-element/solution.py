class Solution:
    def secondLargestElement(self, nums):
        first = second = float('-inf')
        for x in nums:
            if x > first:
                first, second = x, first
            elif first > x > second:
                second = x
        return -1 if second == float('-inf') else second
