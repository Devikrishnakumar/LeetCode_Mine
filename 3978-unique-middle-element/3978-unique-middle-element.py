class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        a=len(nums)//2
        if nums.count(nums[a])==1:
            return True
        else:
            return False

