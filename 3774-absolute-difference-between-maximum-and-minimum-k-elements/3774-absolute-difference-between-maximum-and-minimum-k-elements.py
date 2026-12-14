class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        a=sorted(nums)
        b=sorted(a,reverse=True)
        l=0
        s=0
        for i in range(k):
            l+=b[i]
            s+=a[i]
        return abs(l-s)