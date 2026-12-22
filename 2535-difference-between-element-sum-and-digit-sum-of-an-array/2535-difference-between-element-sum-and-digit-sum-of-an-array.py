class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        a=sum(nums)
        b=0
        for i in nums:
            for x in str(i):
                b+=int(x)
        return a-b