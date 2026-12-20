# [618. Valid Word Square](https://takeuforward.org/practice/dsa/valid-word-square)

![Difficulty: Unspecified](https://img.shields.io/badge/Difficulty-Unspecified-6b7280?style=for-the-badge)

---

## 📝 Problem Statement

Given an array of strings words, return true if it forms a valid word square.

A sequence of strings forms a valid word square if the k^th row and k^th column read the same string, where 0 <= k < max(numRows, numColumns).

### Example 1:

<h4>

**Input:** words = ["mote", "oval", "tele", "else"]</h4><h4>

**Output:** false</h4><h4>

**Explanation:** </h4>

The 2nd row reads "oval", while the 2nd column reads "otel". Thus, it is not a valid word square.

### Example 2:

<h4>

**Input:** words = ["flow", "lore", "oven", "west"]</h4><h4>

**Output:** false</h4><h4>

**Explanation:** </h4>

The 3rd row reads "oven", while the 3rd column reads "lven". Thus, it is not a valid word square.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= words.length <= 500
- 1 <= words[i].length <= 500
- words[i] consists of only lowercase English letters.

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
