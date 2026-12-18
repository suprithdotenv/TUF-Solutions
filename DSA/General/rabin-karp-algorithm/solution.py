class Solution:
    def search(self, pat, txt):
        n, m = len(txt), len(pat)
        res = []
        if m == 0 or m > n:
            return res
        B, MOD = 256, 1000000007
        hp = ht = 0
        power = 1
        for i in range(m):
            hp = (hp * B + ord(pat[i])) % MOD
            ht = (ht * B + ord(txt[i])) % MOD
            if i < m - 1:
                power = (power * B) % MOD
        for i in range(n - m + 1):
            if hp == ht and txt[i:i + m] == pat:
                res.append(i)
            if i < n - m:
                ht = ((ht - ord(txt[i]) * power) * B + ord(txt[i + m])) % MOD
        return res
