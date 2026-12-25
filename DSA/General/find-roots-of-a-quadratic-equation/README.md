# [1034. Find Roots of a Quadratic Equation](https://takeuforward.org/practice/dsa/find-roots-of-a-quadratic-equation)

![Difficulty: Basic](https://img.shields.io/badge/Difficulty-Basic-22c55e?style=for-the-badge)

---

## 📝 Problem Statement

Given three real coefficients a, b, and c, return the two roots of ax² + bx + c = 0 as an array of two strings. The coefficients may be fractional.

- Return real roots in ascending numeric order. If they are equal, return the root twice.
- For complex roots with real part R and imaginary magnitude M, return R+iM first and R-iM second, without spaces inside either string.
- Use double-precision (IEEE 754 binary64) calculations. Round each computed numeric component to the nearest hundredth (ties to even), show exactly two decimal places, and write 0.00 instead of -0.00.

### Example 1:

**Input:** a = 1, b = -3, c = -10

**Output:** ["-2.00", "5.00"]

**Explanation:** The equation factors as (x + 2)(x - 5) = 0. The roots in ascending order are -2 and 5.

### Example 2:

**Input:** a = 1, b = 1, c = 1

**Output:** ["-0.50+i0.87", "-0.50-i0.87"]

**Explanation:** The discriminant is -3. The real part is -0.50, and the imaginary magnitude is √3 / 2, which rounds to 0.87. Return the positive-imaginary root first.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- -1000 ≤ a, b, c ≤ 1000
- a ≠ 0

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
