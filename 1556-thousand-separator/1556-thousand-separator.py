class Solution:
    def thousandSeparator(self, n: int) -> str:
        s=str(n)
        a=""
        c=0
        for i in range(len(s)-1,-1,-1):
            a=s[i]+a
            c+=1
            if c==3 and i!=0:
                a="."+a
                c=0
        return a