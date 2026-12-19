# [515. Count Triplets with Even XOR Set Bits I](https://takeuforward.org/practice/dsa/count-triplets-with-even-xor-set-bits-i)

![Difficulty: Unspecified](https://img.shields.io/badge/Difficulty-Unspecified-6b7280?style=for-the-badge)

---

## 📝 Problem Statement

Given three integer arrays a, b, and c.

Return the number of triplets (a[i], b[j], c[k]), such that the bitwise XOR of the elements of each triplet has an even number of set bits.

### Example 1:

**Input:** a = [1], b = [2], c = [3]

**Output:** 1

**Explanation:**

The only triplet is (a[0], b[0], c[0]) and their XOR is: 1 XOR 2 XOR 3 = 002

### Example 2:

**Input:** a = [1,1], b = [2,3], c = [1,5]

**Output:** 4

**Explanation:**

Consider these four triplets:

(a[0], b[1], c[0]): 1 XOR 3 XOR 1 = 0112

(a[1], b[1], c[0]): 1 XOR 3 XOR 1 = 0112

(a[0], b[0], c[1]): 1 XOR 2 XOR 5 = 1102

(a[1], b[0], c[1]): 1 XOR 2 XOR 5 = 1102

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= a.length, b.length, c.length <= 100
- 0 <= a[i], b[i], c[i] <= 100

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
