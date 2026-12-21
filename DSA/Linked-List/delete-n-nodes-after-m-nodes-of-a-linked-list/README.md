# [519. Delete N Nodes After M Nodes of a Linked List](https://takeuforward.org/practice/dsa/delete-n-nodes-after-m-nodes-of-a-linked-list)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

You are given the **head** of a linked list and two integers **m** and **n** .

Traverse the linked list and remove some nodes in the following way:

- Start with the head as the current node.
- Keep the first **m** nodes starting with the current node.
- Remove the next **n** nodes
- Keep repeating steps **2** and **3** until you reach the end of the list.

Return *the head of the modified list after removing the mentioned nodes.*

### Example 1:

**Input:** head = [1,2,3,4,5,6,7,8,9,10,11,12,13], m = 2, n = 3

**Output:** [1,2,6,7,11,12]

**Explanation:**

Keep the first (m = 2) nodes starting from the head of the linked List&nbsp;(1 ->2) show in black nodes.

Delete the next (n = 3) nodes (3 -> 4 -> 5) show in read nodes.

Continue with the same procedure until reaching the tail of the Linked List.

Head of the linked list after removing nodes is returned.

### Example 2:

**Input:** head = [1,2,3,4,5,6,7,8,9,10,11], m = 1, n = 3

**Output:** [1,5,9]

**Explanation:**

Head of linked list after removing nodes is returned.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- The number of nodes in the list is in the range [1, 10^4].
- 1 <= Node.val <= 10^6
- 1 <= m, n <= 1000

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
