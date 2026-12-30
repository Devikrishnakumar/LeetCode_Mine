class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        a=0
        b=1
        c=1
        while a+b+c<=n:
            if a+b+c==n:
                return True
            a=b
            b=c
            c=a+b
        return False