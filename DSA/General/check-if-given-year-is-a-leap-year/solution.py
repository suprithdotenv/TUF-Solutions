class Solution:
    def isLeapYear(self, year: int) -> str:
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
            return "Yes"
        return "No"
