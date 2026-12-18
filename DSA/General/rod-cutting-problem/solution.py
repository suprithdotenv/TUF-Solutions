class Solution:
    def RodCutting(self, price, n):
        dp = [0] * (n + 1)
        for length in range(1, n + 1):
            best = 0
            for cut in range(1, min(length, len(price)) + 1):
                val = price[cut - 1] + dp[length - cut]
                if val > best:
                    best = val
            dp[length] = best
        return dp[n]
