# [846. Change Every Letter with the Next Lexicographic](https://takeuforward.org/practice/dsa/change-every-letter-with-the-next-lexicographic)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

You are given a string s.

Write a function to replace every alphabetic character in the string with its next letter in the lexicographical order.

- 'a' becomes 'b', 'b' becomes 'c', ..., 'y' becomes 'z', and
- 'z' becomes 'a' (wrap around).
- Similarly, 'A' becomes 'B', ..., 'Y' becomes 'Z', and 'Z' becomes 'A'.

Non-alphabet characters should remain unchanged.

### Example 1:

**Input:** s = "abcdxyz"

**Output:** "bcdeyza"

**Explanation:** Each letter is replaced with the next one. 'z' wraps to 'a'.

### Example 2:

**Input:** s = "Java"

**Output:** "Kbwb"

**Explanation:** J→K, a→b, v→w, a→b

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= s.length <= 10^5
- s may contain uppercase and lowercase English letters and special characters

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
