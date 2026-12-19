class Solution:
    def transformArray(self, arr):
        a = list(arr)
        changed = True
        while changed:
            changed = False
            b = a[:]
            for i in range(1, len(a) - 1):
                if a[i] < a[i - 1] and a[i] < a[i + 1]:
                    b[i] += 1
                    changed = True
                elif a[i] > a[i - 1] and a[i] > a[i + 1]:
                    b[i] -= 1
                    changed = True
            a = b
        return a
