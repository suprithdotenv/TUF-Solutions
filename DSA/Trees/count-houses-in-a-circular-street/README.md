# [637. Count Houses in a Circular Street](https://takeuforward.org/practice/dsa/count-houses-in-a-circular-street)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

You are given an object&nbsp;street&nbsp;of class&nbsp;Street&nbsp;that represents a circular street and a positive integer&nbsp;k&nbsp;which represents a maximum bound for the number of houses in that street (in other words, the number of houses is less than or equal to&nbsp;k). Houses' doors could be open or closed initially.

Initially, you are standing in front of a door to a house on this street. Your task is to count the number of houses in the street.

The class&nbsp;Street&nbsp;contains the following functions which may help you:

- void openDoor(): Open the door of the house you are in front of.
- void closeDoor(): Close the door of the house you are in front of.
- boolean isDoorOpen(): Returns&nbsp;true&nbsp;if the door of the current house is open and&nbsp;false&nbsp;otherwise.
- void moveRight(): Move to the right house.
- void moveLeft(): Move to the left house.

Return&nbsp;ans&nbsp; *which represents the number of houses on this street.*

### Example 1:

**Input:** street = [0,0,0,0], k = 10

**Output:** 4

**Explanation:** There are 4 houses, and all their doors are closed.

The number of houses is less than k, which is 10.

### Example 2:

**Input:** street = [1,0,1,1,0], k = 5

**Output:** 5

**Explanation:** There are 5 houses, and the doors of the 1st, 3rd, and 4th house (moving in the right direction) are open, and the rest are closed.

The number of houses is equal to k, which is 5.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- n == number of houses
- 1 <= n <= k <= 10^3

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
