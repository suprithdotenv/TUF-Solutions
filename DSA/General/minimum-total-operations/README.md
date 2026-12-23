# [994. Minimum Total Operations](https://takeuforward.org/practice/dsa/minimum-total-operations)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

Given an array of integers nums, you can perform any number of operations on this array.

In each operation, you can:

Choose a prefix of the array.

Choose an integer k (which can be negative) and add k to each element in the chosen prefix.

A prefix of an array is a subarray that starts from the beginning of the array and extends to any point within it.

Return the minimum number of operations required to make all elements in arr equal.

### Example 1:

Input: nums = [1,4,2]

Output: 2

Explanation:

Operation 1: Choose the prefix [1, 4] of length 2 and add -2 to each element of the prefix. The array becomes [-1, 2, 2].

Operation 2: Choose the prefix [-1] of length 1 and add 3 to it. The array becomes [2, 2, 2].

Thus, the minimum number of required operations is 2.

### Example 2:

Input: nums = [10,10,10]

Output: 0

Explanation:

All elements are already equal, so no operations are needed.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

1 <= nums.length <= 10^5

-10^9 <= nums[i] <= 10^9

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
