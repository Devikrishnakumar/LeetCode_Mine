class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        a=[]
        b=[]
        for i in range(len(nums)):
            if i==0:
                a.append(0)
            elif i>=1:
                a.append(a[i-1]+nums[i-1])
        for i in range(len(nums)):
            if i==len(nums)-1:
                b.append(0)
            else:
                b.append(sum(nums[i+1:]))
        k=[]
        for i in range(len(nums)):
            k.append(abs(a[i]-b[i]))
        return k
            