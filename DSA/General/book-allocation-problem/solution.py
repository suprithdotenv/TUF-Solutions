class Solution:
    def findPages(self, nums, m):
        n = len(nums)
        if m > n:
            return -1
        lo, hi = max(nums), sum(nums)

        def students(limit):
            cnt, cur = 1, 0
            for x in nums:
                if cur + x > limit:
                    cnt += 1
                    cur = x
                else:
                    cur += x
            return cnt

        while lo < hi:
            mid = (lo + hi) // 2
            if students(mid) <= m:
                hi = mid
            else:
                lo = mid + 1
        return lo
