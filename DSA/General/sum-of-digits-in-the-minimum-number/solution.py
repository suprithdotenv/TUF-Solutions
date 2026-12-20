class Solution:
    def sumOfDigits(self, nums):
        s = sum(int(d) for d in str(abs(min(nums))))
        return 0 if s % 2 else 1
