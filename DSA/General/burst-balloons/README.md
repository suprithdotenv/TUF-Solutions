# [73. Burst balloons](https://takeuforward.org/practice/dsa/burst-balloons)

![Difficulty: Pro](https://img.shields.io/badge/Difficulty-Pro-ef4444?style=for-the-badge)

---

## 📝 Problem Statement

Given n balloons, indexed from 0 to n - 1, each balloon is painted with a number on it represented by an array nums. Burst all the balloons.

If the ith balloon is burst, the coins obtained are **nums[i - 1] * nums[i] * nums[i + 1]** . If i - 1 or i + 1 goes out of bounds of the array, treat it as if there is a balloon with a 1 painted on it.

Return the **maximum coins** that can be collected by bursting the balloons wisely.

### Example 1:

**Input:** nums = [3, 1, 5, 8]

**Output:** 167

**Explanation:**

nums = [3, 1, 5, 8] --> [3, 5, 8] --> [3, 8] --> [8] --> []

coins =&nbsp;3*1*5&nbsp;&nbsp;+&nbsp;&nbsp;3*5*8&nbsp;&nbsp;+&nbsp;1*3*8&nbsp;+ 1*8*1 = 167.

### Example 2:

**Input:** nums = [1, 2, 3, 4]

**Output:** 40

**Explanation:**

nums = [1, 2, 3, 4] --> [1, 2, 4] --> [1, 4] --> [4] --> []

coins = 2*3*4 + 1*2*4 + 1*1*4 + 1*4*1 = 40.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= n <= 300
- 1 <= nums[i] <= 100

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
