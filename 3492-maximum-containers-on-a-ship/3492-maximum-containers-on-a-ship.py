class Solution:
    def maxContainers(self, n: int, w: int, maxWeight: int) -> int:
        k=n*n
        s=k*w
        if s<=maxWeight:
            return k
        else:
            return min(k,maxWeight//w)
       
        