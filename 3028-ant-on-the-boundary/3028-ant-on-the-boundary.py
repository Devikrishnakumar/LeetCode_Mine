class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        r=0
        l=0
        for i in nums:
            r+=i
            if r==0:
                l+=1
        return l