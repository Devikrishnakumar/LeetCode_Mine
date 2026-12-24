class Solution:
    def pivotInteger(self, n: int) -> int:
        for i in range(n+1):
            l=sum(range(1,i+1))
            r=sum(range(i,n+1))
            if l==r:
                return i
        return -1 