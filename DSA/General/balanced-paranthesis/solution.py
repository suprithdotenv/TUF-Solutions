class Solution:
    def isValid(self, str: str) -> bool:
        pairs = {')': '(', ']': '[', '}': '{'}
        st = []
        for ch in str:
            if ch in '([{':
                st.append(ch)
            elif ch in pairs:
                if not st or st[-1] != pairs[ch]:
                    return False
                st.pop()
        return not st
