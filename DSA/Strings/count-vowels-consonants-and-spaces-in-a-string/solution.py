class Solution:
    def count_vowels_consonants_spaces(self, s):
        vowels = consonants = spaces = 0
        for ch in s:
            if ch in 'aeiouAEIOU':
                vowels += 1
            elif ch.isalpha():
                consonants += 1
            elif ch.isspace():
                spaces += 1
        return [vowels, consonants, spaces]
