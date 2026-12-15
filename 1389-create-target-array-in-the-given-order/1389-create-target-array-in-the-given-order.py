class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        a=[]  
        for j in range(len(nums)):
            a.insert(index[j],nums[j])
        return a    
            