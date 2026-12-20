# [603. Sentence Similarity](https://takeuforward.org/practice/dsa/sentence-similarity)

![Difficulty: Unspecified](https://img.shields.io/badge/Difficulty-Unspecified-6b7280?style=for-the-badge)

---

## 📝 Problem Statement

A sentence can be represented as an array of words. For example, the sentence **"She loves coding daily"** can be represented as **arr = ["She", "loves", "coding", "daily"]** .

Given two sentences, **sentence1** and **sentence2** , each represented as a string array, and given an array of word pairs **similarPairs** , where **similarPairs[i] = [x** _ **i** **, y** _ **i** **]** indicates that the words **x** _ **i** and **y** _ **i** are similar.

Return **true** if **sentence1** and **sentence2** are similar, or **false** otherwise.

Two sentences are similar if:

- They have the **same length** (i.e., the same number of words).
- Each word **sentence1[i]** is similar to the corresponding word **sentence2[i]** .

A word is always similar to itself. The similarity relation is **not transitive** , meaning if **(a, b)** and **(b, c)** are similar pairs, it does **not** imply **(a, c)** is similar.

### Example 1:

**Input:**

sentence1 = ["fast", "runner", "wins"]&nbsp;&nbsp;

sentence2 = ["quick", "sprinter", "triumphs"]&nbsp;&nbsp;

similarPairs = [["fast", "quick"], ["runner", "sprinter"], ["wins", "triumphs"]]

**Output:** True

**Explanation:** The sentences have the same length, and each corresponding word has a similarity mapping.

### Example 2:

**Input:**

sentence1 = ["brilliant"]&nbsp;&nbsp;

sentence2 = ["brilliant"]&nbsp;&nbsp;

similarPairs = []

**Output:** True

**Explanation:** A word is always similar to itself.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- **1 <= sentence1.length, sentence2.length <= 1000**
- **1 <= sentence1[i].length, sentence2[i].length <= 20**
- Each word in **sentence1** and **sentence2** consists of English letters.
- **0 <= similarPairs.length <= 1000**
- **similarPairs[i].length == 2**
- **1 <= x** _ **i** **.length, y** _ **i** **.length <= 20**
- **x** _ **i** **and y** _ **i** **consist of lowercase and uppercase English letters.**
- All the pairs **(x** _ **i** **, y** _ **i** **)** are distinct.

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
