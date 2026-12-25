class Solution:
    def maxDistance(self, words: list) -> int:
        # An optimal pair always uses the first or the last word
        n = len(words)
        best = 0
        for i in range(n):
            if words[i] != words[0]:
                best = max(best, i + 1)
            if words[i] != words[-1]:
                best = max(best, n - i)
        return best
