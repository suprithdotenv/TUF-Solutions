class Solution:
    def generateParenthesis(self, n):
        res = []

        def go(cur, op, cl):
            if len(cur) == 2 * n:
                res.append(cur)
                return
            if op < n:
                go(cur + '(', op + 1, cl)
            if cl < op:
                go(cur + ')', op, cl + 1)

        go('', 0, 0)
        return res
