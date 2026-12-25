class Solution:
    def lateFee(self, daysLate):
        total = 0
        for d in daysLate:
            if d <= 1:
                total += d
            elif d <= 5:
                total += 2 * d
            else:
                total += 3 * d
        return total
