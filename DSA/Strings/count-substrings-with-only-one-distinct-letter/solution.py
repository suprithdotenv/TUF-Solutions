class Solution:
    def countLetters(self, S: str) -> int:
        total, run = 0, 0
        for i, c in enumerate(S):
            run = run + 1 if i > 0 and S[i-1] == c else 1
            total += run
        return total
