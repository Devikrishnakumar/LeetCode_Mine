class Solution:
    def alternateDigitSum(self, n: int) -> int:
        s=str(n)
        k=0
        for i in range(len(s)):
            if int(i)%2==0:
                k+=int(s[i])
            else:
                k-=int(s[i])
        return k