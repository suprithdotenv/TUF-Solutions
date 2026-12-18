class Solution:
    def fourSum(self, nums, target):
        a = sorted(nums)
        n = len(a)
        res = []
        for i in range(n - 3):
            if i > 0 and a[i] == a[i - 1]:
                continue
            for j in range(i + 1, n - 2):
                if j > i + 1 and a[j] == a[j - 1]:
                    continue
                l, r = j + 1, n - 1
                while l < r:
                    s = a[i] + a[j] + a[l] + a[r]
                    if s == target:
                        res.append([a[i], a[j], a[l], a[r]])
                        l += 1
                        r -= 1
                        while l < r and a[l] == a[l - 1]:
                            l += 1
                        while l < r and a[r] == a[r + 1]:
                            r -= 1
                    elif s < target:
                        l += 1
                    else:
                        r -= 1
        return res
