class Solution:
    def shortestDistance(self, wordsDict, word1, word2):
        i1 = i2 = -1
        best = float('inf')
        for i, w in enumerate(wordsDict):
            if w == word1:
                i1 = i
            elif w == word2:
                i2 = i
            if i1 != -1 and i2 != -1:
                best = min(best, abs(i1 - i2))
        return best
