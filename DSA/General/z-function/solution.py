class Solution:
    def search(self, text, pattern):
        m = len(pattern)
        s = pattern + chr(1) + text
        n = len(s)
        z = [0] * n
        l = r = 0
        for i in range(1, n):
            if i < r:
                z[i] = min(r - i, z[i - l])
            while i + z[i] < n and s[z[i]] == s[i + z[i]]:
                z[i] += 1
            if i + z[i] > r:
                l, r = i, i + z[i]
        res = []
        for i in range(m + 1, n):
            if z[i] >= m:
                res.append(i - m - 1)
        return res
