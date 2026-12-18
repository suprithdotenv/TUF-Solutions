class Solution:
    def groupAnagrams(self, strs):
        groups = {}
        for w in strs:
            key = "".join(sorted(w))
            groups.setdefault(key, []).append(w)
        return list(groups.values())
