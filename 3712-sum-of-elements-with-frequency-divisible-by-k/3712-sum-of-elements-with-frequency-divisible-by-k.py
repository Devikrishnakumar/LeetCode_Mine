class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        d={}
        c=0
        for i in nums:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
            if value%k==0:
                c+=key*value
        return c