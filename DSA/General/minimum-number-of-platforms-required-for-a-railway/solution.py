class Solution:
    def findPlatform(self, Arrival, Departure):
        arr = sorted(Arrival)
        dep = sorted(Departure)
        n = len(arr)
        i = j = 0
        cur = best = 0
        while i < n:
            if arr[i] <= dep[j]:
                cur += 1
                if cur > best:
                    best = cur
                i += 1
            else:
                cur -= 1
                j += 1
        return best
