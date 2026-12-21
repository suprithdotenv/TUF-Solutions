class Solution(object):
    def isDecomposable(self, s):
        twos = 0
        i, n = 0, len(s)
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            r = (j - i) % 3
            if r == 1:
                return False
            if r == 2:
                twos += 1
                if twos > 1:
                    return False
            i = j
        return twos == 1
