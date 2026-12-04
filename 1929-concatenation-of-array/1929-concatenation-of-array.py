class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        a=[]
        b=[]
        for i in range(len(nums)):
            a.append(nums[i])
            b.append(nums[i])
            r=a+b
        return r
        