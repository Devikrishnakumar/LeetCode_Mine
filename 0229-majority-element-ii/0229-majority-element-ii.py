class Solution(object):
    def majorityElement(self, nums):
        d={}
        a=[]
        n=len(nums)
        l=int(n/3)
        for i in nums:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
            if value>l and key not in a:
                a.append(key)
        return a    