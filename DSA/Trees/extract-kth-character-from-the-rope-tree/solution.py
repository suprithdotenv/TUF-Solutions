class Solution:
    def getKthCharacter(self, root, k):
        def ln(node):
            if not node:
                return 0
            return node.len if node.len > 0 else len(node.val)
        node = root
        while node:
            if node.len == 0 and not node.left and not node.right:
                return node.val[k - 1]
            l = ln(node.left)
            if k <= l:
                node = node.left
            else:
                k -= l
                node = node.right
        return ''
