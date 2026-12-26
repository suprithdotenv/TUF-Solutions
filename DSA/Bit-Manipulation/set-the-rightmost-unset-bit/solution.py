class Solution:
    def setRightmostUnsetBit(self, n: int) -> int:
        # All bits already set
        if n & (n + 1) == 0:
            return n
        return n | (n + 1)
