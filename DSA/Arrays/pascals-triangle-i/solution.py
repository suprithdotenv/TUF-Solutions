class Solution:
    def pascalTriangleI(self, r, c):
        n, k = r - 1, c - 1
        k = min(k, n - k)
        res = 1
        for i in range(k):
            res = res * (n - i) // (i + 1)
        return res
