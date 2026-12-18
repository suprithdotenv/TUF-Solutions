class Solution:
    def longestPalinSubseq(self, s):
        n = len(s)
        if n == 0:
            return 0
        dp = [0] * n
        for i in range(n - 1, -1, -1):
            new = [0] * n
            new[i] = 1
            si = s[i]
            for j in range(i + 1, n):
                if si == s[j]:
                    new[j] = dp[j - 1] + 2
                else:
                    a, b = dp[j], new[j - 1]
                    new[j] = a if a > b else b
            dp = new
        return dp[n - 1]
