class Solution:
    def getLonelyNodes(self, root):
        res = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            if node.left and not node.right:
                res.append(node.left.val)
            if node.right and not node.left:
                res.append(node.right.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return res
