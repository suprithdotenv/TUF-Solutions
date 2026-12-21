# [651. Flip Game](https://takeuforward.org/practice/dsa/flip-game)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

You are playing a **Flip Game** with your friend.

You are given a string **currentState** that contains only **'+'** and **'-'** . You and your friend take turns to flip two consecutive **'++'** into **'--'** . The game ends when a person can no longer make a move, and therefore the other person will be the winner.

Return all possible states of the string **currentState** after one valid move. You may return the answer in any order. If there is no valid move, return an empty list **[]** .

### Example 1:

**Input:** currentState = "++++++"

**Output:** ["--++++", "+--+++", "++--++", "+++--+", "++++--"]

### Example 2:

**Input:** currentState = "++--++"

**Output:** ["--.--++", "++----"]

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= currentState.length <= 500
- currentState[i] is either **'+'** or **'-'** .

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
