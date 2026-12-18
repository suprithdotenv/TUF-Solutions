# [142. Largest BST in Binary Tree](https://takeuforward.org/practice/dsa/largest-bst-in-binary-tree)

![Difficulty: Pro](https://img.shields.io/badge/Difficulty-Pro-ef4444?style=for-the-badge)

---

## 📝 Problem Statement

Given a root of Binary Tree, where the nodes have integer values. Return the size of the **largest subtree** of the binary tree which is also a BST.

A binary search tree (BST) is a binary tree data structure which has the following properties.

- The left subtree of a node contains only nodes with data less than the node’s data.

- The right subtree of a node contains only nodes with data greater than the node’s data.

- Both the left and right subtrees must also be binary search trees.

### Example 1:

**Input:** root = [2, 1, 3]

**Output:** 3

**Explanation:**

The given complete binary tree is a BST consisting of 3 nodes.

<img src="https://static.takeuforward.org/content/1789455966_VS9RJanU.webp">

### Example 2:

**Input:** root = [10, null, 20, null, 30, null, 40, null, 50]

**Output:** 5

**Explanation:**

If we consider the node 10 as root node then it forms the largest BST.

<img src="https://static.takeuforward.org/content/1789455973_Kqxsj59l.webp">

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= Number of Nodes <= 10^4
- 1 <= Node.val <= 10^5

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
