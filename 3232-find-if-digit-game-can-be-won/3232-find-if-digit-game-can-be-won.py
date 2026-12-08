class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        a=0
        b=0
        for i in range(len(nums)):
            if nums[i]>=0 and nums[i]<=9:
                a+=nums[i]
            else:
                b+=nums[i]
        if a==b:
            return False
        else:
            return True
        