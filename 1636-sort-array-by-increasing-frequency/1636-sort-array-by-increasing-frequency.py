class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        a = sorted(nums, key=lambda x: (d[x], -x))
        return a