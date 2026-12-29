class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        a=[]
        c=0
        for i in range(len(nums)-1,-1,-1):
            c+=1
            if nums[i]<=k and nums[i] not in a:
                a.append(nums[i])
            if len(a)==k:
                return c
