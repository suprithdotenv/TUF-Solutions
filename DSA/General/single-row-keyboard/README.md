# [669. Single-Row Keyboard](https://takeuforward.org/practice/dsa/single-row-keyboard)

![Difficulty: Unspecified](https://img.shields.io/badge/Difficulty-Unspecified-6b7280?style=for-the-badge)

---

## 📝 Problem Statement

There is a special keyboard with all keys arranged in a single row.

Given a string keyboard of length 26 representing the layout of the keyboard (indexed from 0 to 25). Initially, your finger starts at index 0. To type a character, you must move your finger to the index of the desired character. The time taken to move from index i to index j is |i - j|.

You want to type a string word. Write a function to compute the total time required to type the word using one finger.

### Example 1:

**Input:** keyboard = "zyxwvutsrqponmlkjihgfedcba", word = "dog"

<h4>

**Output:** 41&nbsp;&nbsp;</h4><h4>

**Explanation:** </h4>
- Move from index **0 → 22** ('d') → Cost = **22**
- Move from index **22 → 11** ('o') → Cost = **11**
- Move from index **11 → 19** ('g') → Cost = **8**
- Total time = **22 + 11 + 8 = 41**

### Example 2:

**Input:** keyboard = "qwertyuiopasdfghjklzxcvbnm", word = "apple"

<h4>

**Output:** 36&nbsp;&nbsp;</h4><h4>

**Explanation:** </h4>
- Move from index **0 → 10** ('a') → Cost = **10**
- Move from index **10 → 8** ('p') → Cost = **2**
- Move from index **8 → 8** ('p') → Cost = **0**
- Move from index **8 → 18** ('l') → Cost = **10**
- Move from index **18 → 4** ('e') → Cost = **14**
- Total time = **10 + 2 + 0 + 10 + 14 = 36**

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- keyboard.length == 26
- keyboard contains each English lowercase letter exactly once in some order.
- 1 <= word.length <= 10⁴
- word[i] is an English lowercase letter.

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
