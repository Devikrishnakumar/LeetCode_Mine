class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
            if value%2!=0:
                return False
        return True