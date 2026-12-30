class Solution:
    def convertToBase7(self, num: int) -> str:
        a=""
        n=abs(num)
        if num==0:
            a+=str(num)
            return a 
        while n>0:
            r=n%7
            a=str(r)+a
            n=n//7
        if num<0:
            a="-"+a
        return a