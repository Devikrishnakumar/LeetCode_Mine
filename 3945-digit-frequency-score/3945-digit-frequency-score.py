class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        d={}
        for i in str(n):
            d[i]=d.get(i,0)+1
        s=0
        for key,value in d.items():    
            s+=int(key)*int(value)
        return s