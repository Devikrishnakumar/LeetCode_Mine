class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        a=[]
        b=[]
        for i in range(1,n+1):
            if i%m==0:
                a.append(i)
            else:
                b.append(i)
        c=sum(a)
        d=sum(b)
        return d-c