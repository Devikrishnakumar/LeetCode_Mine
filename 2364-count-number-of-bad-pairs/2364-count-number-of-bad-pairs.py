class Solution:
    def countBadPairs(self, nums: list[int]) -> int:
        d={}
        c=0
        for i in range(len(nums)):
            k=nums[i]-i
            c+=i-d.get(k,0)
            d[k]=d.get(k,0)+1
        return c