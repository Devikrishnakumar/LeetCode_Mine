class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        a=[]
        for i in range(len(nums)):
            k=len(set(nums[:i+1]))-len(set(nums[i+1:]))
            a.append(k)
        return a  