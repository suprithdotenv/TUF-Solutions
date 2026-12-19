class ConfusingNumberChecker:
    def is_confusing_number(self, n: int) -> bool:
        mp = {'0': '0', '1': '1', '6': '9', '8': '8', '9': '6'}
        s = str(n)
        if any(c not in mp for c in s):
            return False
        r = int(''.join(mp[c] for c in reversed(s)))
        return r != n
