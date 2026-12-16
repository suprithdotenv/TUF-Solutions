# [100. Number of Connected Components in an Undirected Graph](https://takeuforward.org/practice/dsa/number-of-connected-components-in-an-undirected-graph)

![Difficulty: Core](https://img.shields.io/badge/Difficulty-Core-eab308?style=for-the-badge)

---

## 📝 Problem Statement

You have a graph of n nodes. You are given an integer n and an array edges where edges[i] = [a_i, b_i] indicates that there is an edge between a_i and b_i in the graph.

Return the number of connected components in the graph.

### Example 1:

**Input:** n = 5, edges = [[0,1],[1,2],[3,4]]

**Output:** 2

**Explanation:**

- Nodes {0,1,2} form one connected component.
- Nodes {3,4} form another connected component.
- Total number of connected components = 2.

### Example 2:

**Input:** n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]

**Output:** 1

**Explanation:**

- All nodes {0,1,2,3,4} are connected, forming a single connected component.
- Total number of connected components = 1.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= n <= 2000
- 1 <= edges.length <= 5000
- edges[i].length == 2
- 0 <= a_i <= b_i < n
- ai != bi
- There are no repeated edges.

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
