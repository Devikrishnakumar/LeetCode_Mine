class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        s=str(num)
        a=""
        k=s[::-1]
        a=int(k)
        m=str(a)
        b=m[::-1]
        if k==b[::-1]:
            return True
        else:
            return False
        