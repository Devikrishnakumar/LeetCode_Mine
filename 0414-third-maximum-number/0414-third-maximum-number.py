class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        
        a=[]
        b=list(set(nums))
        g=max(b)
        
        c=float("-inf")
        
        a.append(g)
        if len(b)>=3:
            for i in range(len(b)):
                if b[i]<g and b[i]>c:
                    c=b[i]
            a.append(c)
         
            d=float("-inf")
            for i in range(len(b)):
                if b[i]<c and b[i]>d:
                    d=b[i]
            a.append(d)
            return min(a)
        else:
            return max(nums)    

         
         
        