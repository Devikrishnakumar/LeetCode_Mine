class Solution:
    def tribonacci(self, n: int) -> int:
        a=0
        b=1
        c=1
        if n==0:
            return 0
        while n>2:
            k=a+b+c
            a=b
            b=c
            c=k
            n-=1
        return c
        