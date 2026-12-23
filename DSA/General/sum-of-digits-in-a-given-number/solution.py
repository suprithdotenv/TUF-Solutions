class Solution:
    def addDigits(self, num):
        # Digital root: a number and its digit sum are equal modulo 9
        return 0 if num == 0 else 1 + (num - 1) % 9
