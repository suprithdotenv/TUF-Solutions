# [120. Merge Overlapping Subintervals](https://takeuforward.org/practice/dsa/merge-overlapping-subintervals)

![Difficulty: Unspecified](https://img.shields.io/badge/Difficulty-Unspecified-6b7280?style=for-the-badge)

---

## 📝 Problem Statement

Given an array of intervals where **intervals[i] = [start** _ **i** **, end** _ **i** **]** , merge all overlapping intervals and return an array of the **non-overlapping intervals** that cover all the intervals in the input.

You can return the intervals in any order.

### Example 1:

**Input:** intervals = [[1,5],[3,6],[8,10],[15,18]]

**Output:** [[1,6],[8,10],[15,18]]

**Explanation:** Intervals [1,5] and [3,6] overlap, so they are merged into [1,6].

### Example 2:

**Input:** intervals = [[5,7],[1,3],[4,6],[8,10]]

**Output:** [[1,3],[4,7],[8,10]]

**Explanation:** Intervals [4,6] and [5,7] overlap and are merged into [4,7].

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= intervals.length <= 10⁵
- 0 <= start_i <= end_i <= 10⁵

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
