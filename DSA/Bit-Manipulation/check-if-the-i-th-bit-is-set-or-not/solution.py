class Solution:
    def checkIthBit(self, n: int, i: int) -> bool:
        return ((n >> i) & 1) == 1
