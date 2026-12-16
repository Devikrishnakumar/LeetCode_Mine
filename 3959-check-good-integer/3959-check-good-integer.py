class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        c=0
        b=0
        for i in str(n):
            c+=int(i)
            b+=int(i)*int(i)
        s=b-c
        if s>=50:
            return True
        else:
            return False