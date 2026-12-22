class Solution:
    def character_frequency(self, s: str) -> str:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        return ' '.join(ch + str(freq[ch]) for ch in sorted(freq))
