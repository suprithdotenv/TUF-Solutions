class Solution:
    def stockBuySell(self, arr, n, k):
        if not arr or k == 0:
            return 0
        if 2 * k >= len(arr):
            return sum(max(0, arr[i] - arr[i - 1]) for i in range(1, len(arr)))
        NEG = float('-inf')
        buy = [NEG] * (k + 1)
        sell = [0] * (k + 1)
        for p in arr:
            for t in range(1, k + 1):
                b = sell[t - 1] - p
                if b > buy[t]:
                    buy[t] = b
                s = buy[t] + p
                if s > sell[t]:
                    sell[t] = s
        return sell[k]
