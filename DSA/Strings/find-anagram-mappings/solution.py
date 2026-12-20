class Solution:
    def anagramMappings(self, nums1, nums2):
        pos = {}
        for j, v in enumerate(nums2):
            pos.setdefault(v, []).append(j)
        return [pos[v].pop() for v in nums1]
