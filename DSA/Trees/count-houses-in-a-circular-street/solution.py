class Solution:
    def houseCount(self, street, k):
        for _ in range(k):
            street.closeDoor()
            street.moveRight()
        street.openDoor()
        street.moveRight()
        ans = 1
        while not street.isDoorOpen():
            street.moveRight()
            ans += 1
        return ans
