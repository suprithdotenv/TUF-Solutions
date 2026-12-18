import heapq

class Solution:
    def spanningTree(self, V, adj):
        vis = [False] * V
        pq = [(0, 0)]
        total = 0
        while pq:
            w, u = heapq.heappop(pq)
            if vis[u]:
                continue
            vis[u] = True
            total += w
            for e in adj[u]:
                v, wt = e[0], e[1]
                if not vis[v]:
                    heapq.heappush(pq, (wt, v))
        return total
