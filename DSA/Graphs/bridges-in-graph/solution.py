class Solution:
    def criticalConnections(self, V, E):
        adj = [[] for _ in range(V)]
        for idx, e in enumerate(E):
            a, b = e[0], e[1]
            adj[a].append((b, idx))
            adj[b].append((a, idx))
        tin = [-1] * V
        low = [0] * V
        timer = 0
        res = []
        for s in range(V):
            if tin[s] != -1:
                continue
            tin[s] = low[s] = timer
            timer += 1
            # stack entries: (node, parent_edge_id, iterator index)
            stack = [[s, -1, 0]]
            while stack:
                top = stack[-1]
                u, pe, i = top
                if i < len(adj[u]):
                    top[2] += 1
                    v, eid = adj[u][i]
                    if eid == pe:
                        continue
                    if tin[v] == -1:
                        tin[v] = low[v] = timer
                        timer += 1
                        stack.append([v, eid, 0])
                    else:
                        if tin[v] < low[u]:
                            low[u] = tin[v]
                else:
                    stack.pop()
                    if stack:
                        p = stack[-1][0]
                        if low[u] < low[p]:
                            low[p] = low[u]
                        if low[u] > tin[p]:
                            res.append([p, u])
        return res
