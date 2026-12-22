class Solution:
    def shift_characters(self, s: str) -> str:
        out = []
        for ch in s:
            if 'a' <= ch <= 'z':
                out.append(chr((ord(ch) - 97 + 1) % 26 + 97))
            elif 'A' <= ch <= 'Z':
                out.append(chr((ord(ch) - 65 + 1) % 26 + 65))
            else:
                out.append(ch)
        return ''.join(out)
