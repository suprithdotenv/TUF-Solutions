class Solution(object):
    def maxStudentsOnBench(self, students):
        benches = {}
        for student, bench in students:
            benches.setdefault(bench, set()).add(student)
        return max((len(s) for s in benches.values()), default=0)
