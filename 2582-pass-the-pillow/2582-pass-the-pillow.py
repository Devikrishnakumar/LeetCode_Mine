class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        c=1
        t=0
        d=1
        while t<time:
            if 0<c+d<=n:
                c+=d
                t+=1
            else:
                d*=-1
        return c