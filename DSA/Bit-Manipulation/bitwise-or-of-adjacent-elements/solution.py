class Solution:
    def orArray(self, A):
        return [A[i] | A[i + 1] for i in range(len(A) - 1)]
