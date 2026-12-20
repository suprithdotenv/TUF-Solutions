class Solution:
    def stringShift(self, s: str, shift: list[list[int]]) -> str:
        n = len(s)
        if n == 0:
            return s
        net = 0
        for d, a in shift:
            net += a if d == 0 else -a
        net %= n
        return s[net:] + s[:net]
