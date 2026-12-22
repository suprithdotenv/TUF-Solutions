class Solution:
    def rotateArrayByOne(self, nums):
        if nums:
            nums.append(nums.pop(0))
