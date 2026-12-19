class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"
        num &= 0xFFFFFFFF
        d = "0123456789abcdef"
        r = []
        while num:
            r.append(d[num & 15])
            num >>= 4
        return "".join(reversed(r))
