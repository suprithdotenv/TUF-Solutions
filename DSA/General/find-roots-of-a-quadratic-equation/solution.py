import math

class Solution:
    def findRoots(self, a: float, b: float, c: float) -> list[str]:
        def fmt(x):
            s = f"{x:.2f}"
            return "0.00" if s == "-0.00" else s

        d = b * b - 4 * a * c
        if d >= 0:
            s = math.sqrt(d)
            r1 = (-b - s) / (2 * a)
            r2 = (-b + s) / (2 * a)
            return [fmt(min(r1, r2)), fmt(max(r1, r2))]

        real = fmt(-b / (2 * a))
        imag = fmt(abs(math.sqrt(-d) / (2 * a)))
        return [f"{real}+i{imag}", f"{real}-i{imag}"]
