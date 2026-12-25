class Solution:
    def whileLoop(self, d: int) -> int:
        num = d if d > 0 else 10
        total = count = 0
        while count < 50:
            total += num
            num += 10
            count += 1
        return total
