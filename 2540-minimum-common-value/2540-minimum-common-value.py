class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:
        c=[]
        a=set(nums1)
        for i in nums2:
            if i in a:
                c.append(i)
        if len(c)==0:
            return -1
        return min(c)
        