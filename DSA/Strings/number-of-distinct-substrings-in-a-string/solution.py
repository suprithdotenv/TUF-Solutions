class Solution:
    def countDistinctSubstring(self, s):
        # Suffix automaton
        length = [0]
        link = [-1]
        nxt = [{}]
        last = 0
        for ch in s:
            cur = len(length)
            length.append(length[last] + 1)
            link.append(-1)
            nxt.append({})
            p = last
            while p != -1 and ch not in nxt[p]:
                nxt[p][ch] = cur
                p = link[p]
            if p == -1:
                link[cur] = 0
            else:
                q = nxt[p][ch]
                if length[p] + 1 == length[q]:
                    link[cur] = q
                else:
                    clone = len(length)
                    length.append(length[p] + 1)
                    link.append(link[q])
                    nxt.append(dict(nxt[q]))
                    while p != -1 and nxt[p].get(ch) == q:
                        nxt[p][ch] = clone
                        p = link[p]
                    link[q] = clone
                    link[cur] = clone
            last = cur
        total = 0
        for v in range(1, len(length)):
            total += length[v] - length[link[v]]
        return total + 1
