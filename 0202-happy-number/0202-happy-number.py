class Solution:
    def isHappy(self, n: int) -> bool:
        s=str(n)
        z=[]
        while s!="1" and s not in z:
            z.append(s)
            k=0
            for i in s:
                k+=int(i)*int(i)
            s=str(k)
        if s=="1":
            return True
        else:
            return False
