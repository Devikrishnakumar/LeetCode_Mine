class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        a=[]
        for i in range(len(nums)):
            k=0
            for j in str(nums[i]):
                k+=int(j)
            if k==i:
                return i   
        return -1

        