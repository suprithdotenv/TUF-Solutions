class Solution:
    def deleteNodes(self, head, m, n):
        cur = head
        while cur:
            for _ in range(m - 1):
                if not cur: break
                cur = cur.next
            if not cur: break
            nxt = cur.next
            for _ in range(n):
                if not nxt: break
                nxt = nxt.next
            cur.next = nxt
            cur = nxt
        return head
