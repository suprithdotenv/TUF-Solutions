class Solution:
    def tripletCount(self, a, b, c):
        def cnt(arr):
            odd = sum(bin(x).count('1') & 1 for x in arr)
            return len(arr) - odd, odd
        ae, ao = cnt(a)
        be, bo = cnt(b)
        ce, co = cnt(c)
        return ae*be*ce + ae*bo*co + ao*be*co + ao*bo*ce
