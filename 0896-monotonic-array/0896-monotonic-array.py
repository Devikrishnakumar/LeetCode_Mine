class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        i=sorted(nums)
        j=sorted(nums,reverse=True)
        if nums==i or nums==j:
            return True
        else:
            return False
