# [158. Implement Max Heap](https://takeuforward.org/practice/dsa/implement-max-heap)

![Difficulty: Core](https://img.shields.io/badge/Difficulty-Core-eab308?style=for-the-badge)

---

## 📝 Problem Statement

You need to implement the Max Heap with the following given methods.

- insert (x) -> insert value x to the max heap
- getMax -> Output the maximum value from the max heap
- exctractMax -> Remove the maximum element from the heap
- heapSize -> return the current size of the heap
- isEmpty -> returns if heap is empty or not
- changeKey (ind, val) -> update the value at given index to val (index will be given 0-based indexing)
- initializeHeap -> Initialize the heap

**Note:** When extracting max, if both left and right children are equal, you must swap with the LEFT child.

### Example 1:

**Input:** operation = [ "initializeHeap", "insert", "insert", "insert", "getMax", "heapSize", "isEmpty", "exctractMax", "changeKey" , "getMax" ]

nums = [ [4], [1], [10], [0, 16] ]

**Output:** [ null, null, null, null, 10, 3, 0, null, null, 16 ]

**Explanation:**

In 1st operation we initialize the heap to empty heap.

In 2nd, 3rd, 4th operation we insert 4, 1, 10 to the heap respectively. The heap after 4th operation will be -> [10, 4, 1].

In 5th operation we output the maximum element from the heap i.e. 10.

In 6th operation we output the size of the current heap i.e. 3.

In 7th operation we output whether the heap is empty or not i.e. false (0).

In 8th operation we remove the maximum element from heap. So the ne heap becomes -> [4, 1].

In 9th operation we change the 0th index element to 16. So new heap becomes -> [16, 1]. After heapify -> [16, 1].

In 10th operation we output the maximum element of the heap i.e. 16.

### Example 2:

**Input:** operation = [ "initializeHeap", "insert", "insert", "exctractMax", "getMax", "insert", "heapSize", "isEmpty", "exctractMax", "changeKey" , "getMax" ]

nums = [ [4], [1], [4], [0, 2] ]

**Output:** [ null, null, null, null, 1, null, 2, 0, null, null, 2 ]

**Explanation:**

In 1st operation we initialize the heap to empty heap.

In 2nd, 3rd operation we insert 4, 1 to the heap respectively. The heap after 4th operation will be -> [4, 1].

In 4th operation we remove the maximum element from heap. So the ne heap becomes -> [1].

In 5th operation we output the maximum element of the heap i.e. 1.

In 6th operation we operation we insert 4 to the heap. The heap after 6th operation will be -> [4, 1].

In 7th operation we output the size of the current heap i.e. 2.

In 8th operation we output whether the heap is empty or not i.e. false (0).

In 9th operation we remove the maximum element from heap. So the ne heap becomes -> [1].

In 10th operation we change the 0th index element to 2. So new heap becomes -> [2].

In 11th operation we output the maximum element of the heap i.e. 2.

Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

### Constraints

- 1 <= n <= 10^5
- -10^5 <= nums[i] <= 10^5

---

## 💡 Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$
- **Space Complexity:** $\mathcal{O}(1)$

---

<p align="center">
  Generated with ❤️ by <a href="https://github.com/Arora-Sir">Mohit Arora</a> &nbsp;|&nbsp; Practice on <a href="https://takeuforward.org/pricing?affiliate=arorasir">TakeUForward (TUF+)</a> &nbsp;|&nbsp; ⭐ <a href="https://github.com/Arora-Sir/TUFHub">Star TUFHub on GitHub</a>
</p>
