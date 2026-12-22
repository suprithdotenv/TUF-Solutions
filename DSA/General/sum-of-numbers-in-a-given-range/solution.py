class Solution:
    def range_sum(self, l: int, r: int) -> int:
        return (l + r) * (r - l + 1) // 2
