# [699. Array Upper Bound](https://takeuforward.org/practice/dsa/array-upper-bound)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

Write code that enhances all arrays such that you can call the upperBound() method on any array and it will return the last index of a given target number.

**nums** is a sorted ascending array of numbers that may contain duplicates. If the **target** number is not found in the array, return -1.

### Example 1:

**Input:** nums = [3, 4, 5], target = 5

**Output:** 2

**Explanation:**

Last index of target value is 2

### Example 2:

**Input:** nums = [1, 4, 5], target = 2

**Output:** -1

**Explanation:**

Because there is no digit 2 in the array, return -1.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= nums.length <= 10^4
- -10^4 <= nums[i], target <= 10^4
- nums is sorted in ascending order.

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
