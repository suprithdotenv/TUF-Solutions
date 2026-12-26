class Solution:
    def evenOddBit(self, N):
        if N & 1:
            print("Odd")
        else:
            print("Even")
