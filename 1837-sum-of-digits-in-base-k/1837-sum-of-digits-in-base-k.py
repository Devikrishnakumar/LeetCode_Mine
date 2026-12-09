class Solution:
    def sumBase(self, n: int, k: int) -> int:
        s=""
        while n>0:
            s=str(n%k)+s
            n=n//k
        a=list(map(int,s))    
        return sum(a)        