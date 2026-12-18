# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data = val
#         self.left = left
#         self.right = right

class Solution:
    def bstFromPreorder(self, preorder):
        if not preorder:
            return None
        root = TreeNode(preorder[0])
        stack = [root]
        for v in preorder[1:]:
            node = TreeNode(v)
            parent = None
            while stack and stack[-1].data < v:
                parent = stack.pop()
            if parent is not None:
                parent.right = node
            else:
                stack[-1].left = node
            stack.append(node)
        return root
