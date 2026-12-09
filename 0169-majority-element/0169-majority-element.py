class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        d={}
        s=len(nums)/2
        for i in nums:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
            if value>s:
                return key
        