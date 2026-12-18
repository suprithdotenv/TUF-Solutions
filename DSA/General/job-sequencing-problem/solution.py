class Solution:
    def JobScheduling(self, Jobs):
        if not Jobs:
            return [0, 0]
        jobs = sorted(Jobs, key=lambda j: -j[2])
        maxd = max(j[1] for j in jobs)
        parent = list(range(maxd + 1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        cnt = profit = 0
        for j in jobs:
            slot = find(min(j[1], maxd))
            if slot > 0:
                parent[slot] = slot - 1
                cnt += 1
                profit += j[2]
        return [cnt, profit]
