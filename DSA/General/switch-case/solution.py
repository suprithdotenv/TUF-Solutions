class Solution:
    def whichWeekDay(self, day):
        days = ["Monday", "Tuesday", "Wednesday", "Thursday",
                "Friday", "Saturday", "Sunday"]
        print(days[day - 1] if 1 <= day <= 7 else "Invalid")
