# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data = val
#         self.left = left
#         self.right = right

class Solution:
    def rangeSumBST(self, root, low, high):
        total = 0
        stack = [root]
        while stack:
            node = stack.pop()
            if node is None:
                continue
            if low <= node.data <= high:
                total += node.data
            stack.append(node.left)
            stack.append(node.right)
        return total
