class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        a=0
        b=len(nums)
        for i in range(b):
            if b%(i+1)==0:
                a+=nums[i]*nums[i]   
        return a