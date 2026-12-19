class Solution(Reader4):
    def read(self, buf, n):
        r4 = getattr(self, 'read4', None) or read4
        total = 0
        tmp = [''] * 4
        while total < n:
            cnt = r4(tmp)
            if cnt == 0:
                break
            k = min(cnt, n - total)
            for j in range(k):
                idx = total + j
                if idx < len(buf):
                    buf[idx] = tmp[j]
                else:
                    buf.append(tmp[j])
            total += k
            if cnt < 4:
                break
        return total
