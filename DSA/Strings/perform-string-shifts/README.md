# [599. Perform String Shifts](https://takeuforward.org/practice/dsa/perform-string-shifts)

![Difficulty: Unspecified](https://img.shields.io/badge/Difficulty-Unspecified-6b7280?style=for-the-badge)

---

## 📝 Problem Statement

You are given a string s containing lowercase English letters and a matrix shift, where shift[i] = [directionᵢ, amountᵢ]:

- directionᵢ can be 0 (for left shift) or 1 (for right shift).
- amountᵢ is the number of positions by which the string s should be shifted.
- A left shift by 1 means removing the first character of s and appending it to the end.
- A right shift by 1 means removing the last character of s and adding it to the beginning.

Return the final string after applying all shift operations.

### Example 1:

<h4>

**Input:** s = "xyz", shift = [[1,2],[0,1]]</h4><h4>

**Output:** "zxy"&nbsp;&nbsp;</h4><h4>

**Explanation:** </h4>
- [1,2] means shift right by 2: "xyz" → "yzx"
- [0,1] means shift left by 1: "yzx" → "zxy"

### Example 2:

<h4>

**Input:** s = "hello", shift = [[0,3],[1,2]]</h4><h4>

**Output:** "elloh"&nbsp;&nbsp;</h4><h4>

**Explanation:** </h4>
- [0,3] means shift left by 3: "hello" → "lohel"
- [1,2] means shift right by 2: "lohel" → "elloh"

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= s.length <= 100
- s consists only of lowercase English letters.
- 1 <= shift.length <= 100
- shift[i].length == 2
- directionᵢ is either 0 or 1.
- 0 <= amountᵢ <= 100

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
