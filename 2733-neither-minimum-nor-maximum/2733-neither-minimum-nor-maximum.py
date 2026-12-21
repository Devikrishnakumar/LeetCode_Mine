class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        a=min(nums)
        b=max(nums)
        c=0
        for x in nums:
            if x!=a and x!=b:
                c=1
                return x
                break
        if c==0:
            return -1 
        