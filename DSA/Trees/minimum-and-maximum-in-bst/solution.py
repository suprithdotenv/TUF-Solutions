"""
Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""

class Solution:
    def findMinMax(self, root):
        if root is None:
            return []
        low = root
        while low.left:
            low = low.left
        high = root
        while high.right:
            high = high.right
        return [low.val, high.val]
