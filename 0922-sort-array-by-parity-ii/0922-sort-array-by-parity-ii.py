class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        a=[]
        b=[]
        c=[]
        for i in nums:
            if i%2==0:
                a.append(i)
            else:
                b.append(i)
        for i in range(len(a)):
            c.append(a[i])
            c.append(b[i])
        return c
        