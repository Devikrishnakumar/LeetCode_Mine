class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        a=[]
        b=[]
        c=[]
        for i,j in enumerate(nums):
            if i%2==0:
                a.append(j)
            else:
                b.append(j)
        a.sort()
        b.sort(reverse=True)
        for i in range(len(a)):
            c.append(a[i])
            if i<len(b):
                c.append(b[i])
        return c