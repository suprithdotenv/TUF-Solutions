class Solution:
    def capitalize_first_last(self, s: str) -> str:
        out = []
        for w in s.split(' '):
            if len(w) <= 1:
                out.append(w.upper())
            else:
                out.append(w[0].upper() + w[1:-1] + w[-1].upper())
        return ' '.join(out)
