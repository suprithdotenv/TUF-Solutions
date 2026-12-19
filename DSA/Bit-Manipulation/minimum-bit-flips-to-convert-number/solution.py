class Solution:
    def minBitsFlip(self, start, goal):
        return bin(start ^ goal).count('1')
