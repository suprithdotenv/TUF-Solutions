class Solution:
    def primeUptoN(self, n):
        if n < 2:
            return 0
        sieve = [True] * (n + 1)
        sieve[0] = sieve[1] = False
        i = 2
        while i * i <= n:
            if sieve[i]:
                for j in range(i * i, n + 1, i):
                    sieve[j] = False
            i += 1
        return sum(sieve)
