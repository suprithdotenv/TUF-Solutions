class Solution:
    def isomorphicString(self, s : str, t : str) -> bool:
        if len(s) != len(t):
            return False
        a, b = {}, {}
        for x, y in zip(s, t):
            if a.get(x, y) != y or b.get(y, x) != x:
                return False
            a[x] = y
            b[y] = x
        return True
