class Solution:
    def areSentencesSimilar(self, sentence1, sentence2, similarPairs):
        if len(sentence1) != len(sentence2):
            return False
        pairs = set()
        for a, b in similarPairs:
            pairs.add((a, b))
            pairs.add((b, a))
        return all(a == b or (a, b) in pairs for a, b in zip(sentence1, sentence2))
