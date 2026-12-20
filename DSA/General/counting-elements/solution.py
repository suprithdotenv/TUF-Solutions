class Solution:
    def countElements(self, arr):
        s = set(arr)
        return sum(1 for x in arr if x + 1 in s)
