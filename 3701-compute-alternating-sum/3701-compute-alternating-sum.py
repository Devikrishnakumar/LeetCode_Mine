class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        odd=[]
        even=[]   
        for i in range(len(nums)):
            if i%2==0:
                odd.append(nums[i])
            else:
                even.append(nums[i])
        return sum(odd)-sum(even)
     