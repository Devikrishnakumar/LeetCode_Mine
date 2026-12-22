class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        a=sum(nums)
        s=""
        b=0
        for i in nums:
            s+=str(i)
            for x in str(i):
                b+=int(x)
        return a-b