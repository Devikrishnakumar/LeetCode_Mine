class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        s=arrivalTime+delayedTime
        if s>=24:
            d=s-24
            return d
        else:
            return s