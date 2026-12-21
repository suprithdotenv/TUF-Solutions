# [811. Winner of the Linked List Game](https://takeuforward.org/practice/dsa/winner-of-the-linked-list-game)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

You are given the&nbsp;head&nbsp;of a linked list of&nbsp; **even** &nbsp;length containing integers.

Each&nbsp; **odd-indexed** &nbsp;node contains an odd integer and each&nbsp; **even-indexed** &nbsp;node contains an even integer.

We call each even-indexed node and its next node a&nbsp; **pair** , e.g., the nodes with indices&nbsp;0&nbsp;and&nbsp;1&nbsp;are a pair, the nodes with indices&nbsp;2&nbsp;and&nbsp;3&nbsp;are a pair, and so on.

For every&nbsp; **pair** , we compare the values of the nodes in the pair:

- If the odd-indexed node is higher, the&nbsp;"Odd"&nbsp;team gets a point.
- If the even-indexed node is higher, the&nbsp;"Even"&nbsp;team gets a point.

Return&nbsp; *the name of the team with the* **higher** *points, if the points are equal, return* &nbsp;"Tie".

### Example 1:

**Input:** head = [2,1]

**Output:** "Even"

**Explanation:** There is only one pair in this linked list and that is&nbsp;(2,1). Since&nbsp;2 > 1, the Even team gets the point.

Hence, the answer would be&nbsp;"Even".

### Example 2:

**Input:** head = [2,5,4,7,20,5]

**Output:** "Odd"

**Explanation:** There are&nbsp;3&nbsp;pairs in this linked list. Let's investigate each pair individually:

(2,5)&nbsp;-> Since&nbsp;2 < 5, The Odd team gets the point.

(4,7)&nbsp;-> Since&nbsp;4 < 7, The Odd team gets the point.

(20,5)&nbsp;-> Since&nbsp;20 > 5, The Even team gets the point.

The Odd team earned&nbsp;2&nbsp;points while the Even team got&nbsp;1&nbsp;point and the Odd team has the higher points.

Hence, the answer would be&nbsp;"Odd".

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- The number of nodes in the list is in the range&nbsp;[2, 100].
- The number of nodes in the list is even.
- 1 <= Node.val <= 100
- The value of each odd-indexed node is odd.
- The value of each even-indexed node is even.

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
