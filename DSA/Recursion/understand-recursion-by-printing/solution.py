class Solution:
    def understandRecursion(self, n: int) -> None:
        print(f"Entering recursion with n = {n}")
        if n > 0:
            self.understandRecursion(n - 1)
        print(f"Exiting recursion with n = {n}")
