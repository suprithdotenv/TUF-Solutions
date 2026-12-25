# [Remove Abundant Characters](https://takeuforward.org/practice/dsa/remove-abundant-characters)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

You are given a string s of lowercase English characters and an integer k. You have to remove all characters that occur k or more times in the string.

Return the final string.

**Note** : The final string can be empty.

### Example 1:

**Input:** &nbsp;s = "aadbbcccca", k = 3

**Output:** &nbsp;"dbb"

**Explanation:**

Character frequencies in&nbsp;s:

- 'a'&nbsp;appears 3 times
- 'd'&nbsp;appears 1 time
- 'b'&nbsp;appears 2 times
- 'c'&nbsp;appears 4 times

'a' and 'c' appear k or more times. Hence 'a' and 'c' will be removed from the string.

Final string = "dbb".

### Example 2:

**Input:** &nbsp;s = "xyz", k = 2

**Output:** &nbsp;"xyz"

**Explanation:**

All characters ('x',&nbsp;'y',&nbsp;'z') appear exactly once, which is fewer than 2. Thus the whole string is returned.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= s.length <= 100
- s contains only lowercase English characters
- 1 <= k <= 100

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
