import sys
sys.setrecursionlimit(1 << 20)

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data = val
#         self.left = left
#         self.right = right

class Solution:
    def largestBST(self, root):
        INF = float('inf')
        best = [0]

        # returns (min, max, size); size = -1 means not a BST
        def go(node):
            if node is None:
                return (INF, -INF, 0)
            lmin, lmax, ls = go(node.left)
            rmin, rmax, rs = go(node.right)
            v = node.data
            if ls >= 0 and rs >= 0 and lmax < v < rmin:
                size = ls + rs + 1
                if size > best[0]:
                    best[0] = size
                return (min(lmin, v), max(rmax, v), size)
            return (-INF, INF, -1)

        go(root)
        return best[0]
