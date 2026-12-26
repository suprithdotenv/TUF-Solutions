s = input().strip()
try:
    n = int(s)
    print("Valid" if -100 <= n <= 100 else "Invalid")
except ValueError:
    print("Invalid")
