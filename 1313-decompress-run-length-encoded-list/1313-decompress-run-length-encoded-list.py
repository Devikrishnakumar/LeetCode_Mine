class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        a=[]
        for i in range(0,len(nums),2):
            f=nums[i]
            v=nums[i+1]
            for j in range(f):
                a.append(v)
        return a