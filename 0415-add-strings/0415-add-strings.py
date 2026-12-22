class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i=len(num1)-1
        j=len(num2)-1
        c=0
        a=""
        while i>=0 or j>=0 or c:
            x=int(num1[i]) if i>=0 else 0
            y=int(num2[j]) if j>=0 else 0
            s=x+y+c
            c=s//10
            a=str(s%10)+a
            i-=1
            j-=1
        return a
