class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        a=""
        b=min(nums1)
        c=min(nums2)
        k=""
        f=0
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i]==nums2[j]:
                    f=1
                    a+=str(nums1[i])
        if f==0:
            k+=str(b)
            k+=str(c)
            l = str(c) + str(b)
            return min(int(k), int(l))
        else:
            return int(min(a))