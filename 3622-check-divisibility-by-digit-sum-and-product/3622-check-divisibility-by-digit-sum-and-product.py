class Solution:
    def checkDivisibility(self, n: int) -> bool:
        s=str(n)
        a=0
        b=1
        for i in s:
            a+=int(i)
            b*=int(i)
        if n%(a+b)==0:
            return True
        else:
            return False
            
        