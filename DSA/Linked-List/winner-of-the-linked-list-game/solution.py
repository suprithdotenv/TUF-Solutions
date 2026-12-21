class Solution:
    def gameResult(self, head) -> str:
        odd = even = 0
        cur = head
        while cur and cur.next:
            if cur.val > cur.next.val:
                even += 1
            elif cur.val < cur.next.val:
                odd += 1
            cur = cur.next.next
        if odd > even:
            return "Odd"
        if even > odd:
            return "Even"
        return "Tie"
