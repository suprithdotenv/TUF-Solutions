class Solution:
    def minMaxDigits(self, N: int) -> list:
        digits = [int(d) for d in str(N)]
        return [min(digits), max(digits)]
