class Solution:
    def findPalindromes(self, min_val: int, max_val: int) -> list[int]:
        res = []
        for x in range(min_val, max_val + 1):
            s = str(x)
            if s == s[::-1]:
                res.append(x)
        return res
