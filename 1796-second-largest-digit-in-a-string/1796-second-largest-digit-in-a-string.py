class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i.isdigit() and int(i) not in a:
                a.append(int(i))
        if len(a)<2:
            return -1
        c=max(a)
        b=0
        for i in range(len(a)):
            if a[i]<c and a[i]>b:
                b=int(a[i])
        
        return b
        