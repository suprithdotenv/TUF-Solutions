class Solution:
    def toHexspeak(self, num: str) -> str:
        h = format(int(num), 'X').replace('0', 'O').replace('1', 'I')
        return h if all(c in 'ABCDEFIO' for c in h) else 'ERROR'
