class Solution:
    def aggressiveCows(self, nums, k):
        a = sorted(nums)

        def can(d):
            cnt, last = 1, a[0]
            for x in a[1:]:
                if x - last >= d:
                    cnt += 1
                    last = x
                    if cnt >= k:
                        return True
            return cnt >= k

        lo, hi, ans = 1, a[-1] - a[0], 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if can(mid):
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans
