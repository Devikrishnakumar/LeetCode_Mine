class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            if i%2==0:
                d[i]=d.get(i,0)+1
        a=float("-inf")
        b=float("-inf")
        for key,value in d.items():
            if value>a:
                a=value
                b=key
            elif value==a and key<b:
                b=key
        if b>=0:
            return b
        else:
            return -1


            
               