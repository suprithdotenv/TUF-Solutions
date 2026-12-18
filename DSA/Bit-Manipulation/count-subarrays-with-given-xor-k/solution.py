class Solution:
    def subarraysWithXorK(self, nums, k):
        freq = {0: 1}
        x = 0
        cnt = 0
        for v in nums:
            x ^= v
            cnt += freq.get(x ^ k, 0)
            freq[x] = freq.get(x, 0) + 1
        return cnt
