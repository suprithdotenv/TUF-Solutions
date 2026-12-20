class Solution:
    def fixedPoint(self, arr):
        lo, hi, ans = 0, len(arr) - 1, -1
        while lo <= hi:
            m = (lo + hi) // 2
            if arr[m] >= m:
                if arr[m] == m:
                    ans = m
                hi = m - 1
            else:
                lo = m + 1
        return ans
