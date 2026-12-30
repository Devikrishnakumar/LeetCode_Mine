class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        a=0
        if len(timeSeries)==0:
            return 0
        for i in range(len(timeSeries)-1):
           a+=min(timeSeries[i+1] - timeSeries[i],duration)
        return a+duration