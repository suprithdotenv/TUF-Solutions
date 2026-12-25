from collections import Counter

class Solution:
    def findOddCharactersOfNumber(self, n: int) -> int:
        words = ["zero", "one", "two", "three", "four",
                 "five", "six", "seven", "eight", "nine"]
        freq = Counter("".join(words[int(d)] for d in str(n)))
        return sum(1 for c in freq.values() if c % 2 == 1)
