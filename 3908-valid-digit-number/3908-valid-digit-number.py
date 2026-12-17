class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        c=0
        if str(n)[0]!=str(x):
            for i in str(n):
                if i==str(x):
                    c+=1
            if c>=1:
                return True
            else:
                return False
        else:
            return False