class Solution:

    def __init__(self):
        self.h = []

    def initializeHeap(self):
        self.h = []

    def _up(self, i):
        h = self.h
        while i > 0:
            p = (i - 1) // 2
            if h[i] < h[p]:
                h[i], h[p] = h[p], h[i]
                i = p
            else:
                break

    def _down(self, i):
        h = self.h
        n = len(h)
        while True:
            l, r, s = 2 * i + 1, 2 * i + 2, i
            if l < n and h[l] < h[s]:
                s = l
            if r < n and h[r] < h[s]:
                s = r
            if s == i:
                break
            h[i], h[s] = h[s], h[i]
            i = s

    def insert(self, key):
        self.h.append(key)
        self._up(len(self.h) - 1)

    def changeKey(self, index, new_val):
        old = self.h[index]
        self.h[index] = new_val
        if new_val < old:
            self._up(index)
        else:
            self._down(index)

    def extractMin(self):
        h = self.h
        if not h:
            return
        last = h.pop()
        if h:
            h[0] = last
            self._down(0)

    def isEmpty(self):
        return len(self.h) == 0

    def getMin(self):
        return self.h[0]

    def heapSize(self):
        return len(self.h)
