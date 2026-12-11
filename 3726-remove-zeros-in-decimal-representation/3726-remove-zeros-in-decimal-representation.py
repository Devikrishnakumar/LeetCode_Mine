class Solution:
    def removeZeros(self, n: int) -> int:
        s=""
        num=str(n)
        for i in range(len(num)):
            if num[i]=="0":
                continue
            else:
               s+=str(num[i])
        return int(s)
        