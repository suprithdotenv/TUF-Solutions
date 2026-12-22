class Solution:
    def countOdd(self, arr, n):
        return sum(1 for x in arr if x % 2 == 1)
