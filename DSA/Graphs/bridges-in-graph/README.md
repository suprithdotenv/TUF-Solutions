# [143. Bridges in graph](https://takeuforward.org/practice/dsa/bridges-in-graph)

![Difficulty: Pro](https://img.shields.io/badge/Difficulty-Pro-ef4444?style=for-the-badge)

---

## 📝 Problem Statement

Given an undirected connected Graph with V vertices (Numbered from 0 to V-1) and E edges. An edge is represented [a_i, b_i] denoting that there is an edge from vertex a_i to b_i&nbsp;.&nbsp;An edge is called a bridge if its removal makes some vertex unable to reach another vertex.

Return all **bridges** in the graph in any order.

### Example 1:

<img src="https://static.takeuforward.org/content/1787648498_ZF2Ksied.webp">

**Input:** V = 4, E = [ [0,1],[1,2],[2,0],[1,3] ]

**Output:** [ [1, 3] ]

**Explanation:** The edge [1, 3] is the critical edge because if we remove the edge the graph will be divided into 2 components.

### Example 2:

<img src="https://static.takeuforward.org/content/1787648534_R79KrhnM.webp">

**Input:** V = 3, E = [[0,1],[1,2],[2,0]]

**Result:** []

**Explanation:** There no bridges in the graph.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 2 <= V, E <= 10^4
- 0 <= a_i, b_i <= V - 1

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
