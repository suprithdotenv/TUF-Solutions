class Solution:
    def countDigit(self, n):
        if n == 0:
            return 1
        n = abs(n)
        cnt = 0
        while n > 0:
            cnt += 1
            n //= 10
        return cnt
