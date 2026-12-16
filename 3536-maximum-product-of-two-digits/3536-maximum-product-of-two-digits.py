class Solution:
    def maxProduct(self, n: int) -> int:
        s=str(n)
        a=[]
        for i in s:
            a.append(int(i))
        a.sort()
        c=a[-1]*a[-2]
        return c