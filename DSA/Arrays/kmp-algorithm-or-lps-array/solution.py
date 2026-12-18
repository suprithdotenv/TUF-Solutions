class Solution:
    def search(self, pat, txt):
        m, n = len(pat), len(txt)
        res = []
        if m == 0 or m > n:
            return res
        lps = [0] * m
        k = 0
        for i in range(1, m):
            while k > 0 and pat[i] != pat[k]:
                k = lps[k - 1]
            if pat[i] == pat[k]:
                k += 1
            lps[i] = k
        k = 0
        for i in range(n):
            while k > 0 and txt[i] != pat[k]:
                k = lps[k - 1]
            if txt[i] == pat[k]:
                k += 1
            if k == m:
                res.append(i - m + 1)
                k = lps[k - 1]
        return res
