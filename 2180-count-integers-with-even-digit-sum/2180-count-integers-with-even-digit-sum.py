class Solution:
    def countEven(self, num: int) -> int:
        a=[]
        for i in range(1,num+1):
            s=0
            for x in str(i):
                s+=int(x)
            if s%2==0:    
              a.append(s)
        return len(a)
        