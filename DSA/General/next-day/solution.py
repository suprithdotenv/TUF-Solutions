import re

class Solution:
    def nextDay(self, dateStr: str) -> str:
        y, m, d = map(int, re.findall(r"[0-9]+", str(dateStr))[:3])
        leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
        month_days = [31, 29 if leap else 28, 31, 30, 31, 30,
                      31, 31, 30, 31, 30, 31]
        d += 1
        if d > month_days[m - 1]:
            d -= month_days[m - 1]
            m += 1
            if m > 12:
                m = 1
                y += 1
        return f"{y:04d}-{m:02d}-{d:02d}"
