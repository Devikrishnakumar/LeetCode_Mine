class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        t=0
        s=x
        while x>0:
            t+=x%10
            x//=10
        if s%t==0:
            return t
        else:
            return -1



