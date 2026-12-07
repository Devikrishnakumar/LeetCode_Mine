class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        s=sum(nums)
        k=len(nums)
        c=0
        for i in range(k+1):
            c+=i
            m=c-s
        return m


        





        