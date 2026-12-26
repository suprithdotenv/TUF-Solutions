from collections import Counter

class Solution:
    def equalFrequency(self, word: str) -> bool:
        freq = Counter(word)
        # Try removing one occurrence of each distinct letter
        for ch in list(freq):
            freq[ch] -= 1
            counts = {c for c in freq.values() if c > 0}
            freq[ch] += 1
            if len(counts) == 1:
                return True
        return False
