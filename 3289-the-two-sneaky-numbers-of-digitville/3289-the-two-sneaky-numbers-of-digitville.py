class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        a=[]
        for i in range(len(nums)):
            if nums.count(nums[i])>1 and nums[i] not in a:
                a.append(nums[i])
        return a