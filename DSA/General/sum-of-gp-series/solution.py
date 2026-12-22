class Solution:
    def sumOfGP(self, a: float, r: float, n: int) -> float:
        if r == 1:
            return float(a * n)
        return a * (float(r) ** n - 1) / (r - 1)
