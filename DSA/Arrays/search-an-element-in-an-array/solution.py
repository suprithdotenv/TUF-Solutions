class Solution:
    def searchElement(self, arr, k):
        for i, x in enumerate(arr):
            if x == k:
                return i
        return -1
