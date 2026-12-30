class Solution:
    def minimumChairs(self, s: str) -> int:
        a=0
        b=0
        for i in s:
            if i=='E':
                a+=1
                b=max(a,b)
            else:
                a-=1
        return b