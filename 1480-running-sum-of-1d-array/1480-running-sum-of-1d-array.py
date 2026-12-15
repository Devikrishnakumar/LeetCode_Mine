class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        a=[]
        s = 0
        for i in range(1):
            for j in range(len(nums)):
                z=nums[i:j+1]
                a.append(sum(z))
        return a
