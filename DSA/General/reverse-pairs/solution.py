from typing import List

class Solution:
    def reversePairs(self, nums: List[int]) -> int:
        def sort_count(a):
            n = len(a)
            if n <= 1:
                return a, 0
            mid = n // 2
            left, c1 = sort_count(a[:mid])
            right, c2 = sort_count(a[mid:])
            cnt = c1 + c2
            j = 0
            m = len(right)
            for x in left:
                while j < m and x > 2 * right[j]:
                    j += 1
                cnt += j
            merged = []
            i = j = 0
            while i < len(left) and j < m:
                if left[i] <= right[j]:
                    merged.append(left[i]); i += 1
                else:
                    merged.append(right[j]); j += 1
            merged.extend(left[i:])
            merged.extend(right[j:])
            return merged, cnt

        return sort_count(list(nums))[1]
