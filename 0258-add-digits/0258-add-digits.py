class Solution:
    def addDigits(self, num: int) -> int:
        s=str(num)
        while len(s)>1:
            z=0
            for i in s:
                z+=int(i)
            s=str(z)
        return int(s)
            