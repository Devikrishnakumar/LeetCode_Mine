class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        k = max(d.values())
        m = 0
        for key,value in d.items():
            if value==k:
                m+=value
        return m

                