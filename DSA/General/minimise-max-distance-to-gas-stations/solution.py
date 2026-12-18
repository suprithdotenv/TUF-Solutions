import math

class Solution:
    def minimiseMaxDistance(self, arr, k):
        gaps = [arr[i] - arr[i - 1] for i in range(1, len(arr))]
        if not gaps:
            return 0.0
        lo, hi = 0.0, float(max(gaps))
        if hi == 0:
            return 0.0
        for _ in range(100):
            mid = (lo + hi) / 2
            if mid <= 0:
                lo = mid
                continue
            need = 0
            for g in gaps:
                c = int(g / mid)
                if c * mid == g:
                    c -= 1
                need += c
                if need > k:
                    break
            if need <= k:
                hi = mid
            else:
                lo = mid
        return hi
