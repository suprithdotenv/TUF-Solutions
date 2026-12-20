class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        pos = {c: i for i, c in enumerate(keyboard)}
        cur, total = 0, 0
        for c in word:
            total += abs(pos[c] - cur)
            cur = pos[c]
        return total
