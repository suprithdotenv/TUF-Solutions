class Solution:
    def validWordSquare(self, words):
        n = len(words)
        for i, w in enumerate(words):
            for j, c in enumerate(w):
                if j >= n or i >= len(words[j]) or words[j][i] != c:
                    return False
        return True
