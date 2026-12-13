class Solution:
    def minElement(self, nums: List[int]) -> int:
        a=[]
        for i in nums:
            s=0
            for j in str(i):
                s+=int(j)
            a.append(s)
        return min(a)

       
    
        