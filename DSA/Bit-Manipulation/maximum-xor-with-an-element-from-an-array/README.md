# [115. Maximum Xor with an element from an array](https://takeuforward.org/practice/dsa/maximum-xor-with-an-element-from-an-array)

![Difficulty: Pro](https://img.shields.io/badge/Difficulty-Pro-ef4444?style=for-the-badge)

---

## 📝 Problem Statement

Given an array nums consisting of non-negative integers and a queries array, where queries[i] = [x_i, m_i].

The answer to the i^th query is the **maximum bitwise XOR** value of x_i and any element of nums that does not exceed m_i. In other words, the answer is max(nums[j] XOR x_i) for all j such that nums[j] <= m_i. If all elements in nums are larger than m_i, then the answer is -1.

Return an integer array answer where answer.length == queries.length and answer[i] is the answer to the i^th query.

### Example 1:

**Input:** nums = [4, 9, 2, 5, 0, 1] , queries = [ [3, 0], [3, 10], [7, 5], [7,9] ]

**Output:** [3, 10, 7, 14]

**Explanation:**

1^st query : x = 3, m = 0. There are only one numbers less than equal to m i.e 0. 0 XOR 3 = 3. The answer is 3.

2^nd query : x = 3, m = 10. The maximum XOR is 3 XOR 9 = 10.

3^rd query : x = 7, m = 5. The maximum XOR is 7 XOR 0 = 7.

4^th query : x = 7, m = 9. The maximum XOR is 7 XOR 9 = 14.

### Example 2:

**Input:** nums = [0, 1, 2, 3, 4] , queries = [ [3, 1], [1, 3], [5, 6] ]

**Output:** [3, 3, 7]

**Explanation:**

1^st query : x = 3, m = 1. There are only two numbers less than equal to m i.e 0 , 1. 0 XOR 3 = 3, 1 XOR 3 = 2. The larger value is 3.

2^nd query : x = 1, m = 3. The maximum XOR is 1 XOR 2 = 3

3^rd query : x = 5, m = 6. The maximum XOR is 5 XOR 2 = 7.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= nums.length , queries.length <= 10^5
- queries[i].length == 2
- 0 <= nums[i] , x_i , m_i <= 10^9

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
