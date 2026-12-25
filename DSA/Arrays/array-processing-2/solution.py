class Solution:
    def matrixSum(self, matrix, n, m):
        return sum(sum(row) for row in matrix)
