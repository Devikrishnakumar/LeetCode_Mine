class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        a=sum(nums)
        s=""
        b=0
        for i in nums:
            s+=str(i)
        for i in s:
            b+=int(i)
        return a-b