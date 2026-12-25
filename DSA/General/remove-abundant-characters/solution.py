from collections import Counter

class Solution:
    def removeAbundantCharacters(self, s: str, k: int) -> str:
        freq = Counter(s)
        return "".join(c for c in s if freq[c] < k)
