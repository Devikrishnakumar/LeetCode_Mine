class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        c=0
        for i in nums:
            a=i%3
            b=3-i%3
            c+=min(a,b)
        return c

        