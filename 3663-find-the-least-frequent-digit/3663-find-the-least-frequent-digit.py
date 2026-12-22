class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        a=[]
        d={}
        for i in str(n):
            d[i]=d.get(i,0)+1
        m=min(d.values())
        for key,value in d.items():
            if value==m:
                a.append(int(key))
        return min(a)