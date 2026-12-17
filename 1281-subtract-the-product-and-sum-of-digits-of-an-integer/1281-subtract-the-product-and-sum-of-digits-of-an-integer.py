class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        s=str(n)
        a=1
        b=0
        for i in s:
            a*=int(i)
            b+=int(i)
        return a-b