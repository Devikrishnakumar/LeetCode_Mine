class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
             if value > 1:
                for j in range(2, value):
                    if value % j == 0:
                        break
                else:
                    return True
        return False