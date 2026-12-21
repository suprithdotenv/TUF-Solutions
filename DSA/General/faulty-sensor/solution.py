class Solution:
    def badSensor(self, sensor1: list[int], sensor2: list[int]) -> int:
        n = len(sensor1)
        i = 0
        while i < n and sensor1[i] == sensor2[i]:
            i += 1
        if i >= n - 1:
            return -1
        s1_bad = sensor1[i:n-1] == sensor2[i+1:]
        s2_bad = sensor2[i:n-1] == sensor1[i+1:]
        if s1_bad and not s2_bad:
            return 1
        if s2_bad and not s1_bad:
            return 2
        return -1
