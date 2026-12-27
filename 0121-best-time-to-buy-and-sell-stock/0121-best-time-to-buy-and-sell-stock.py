class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        a = 0                  
        low = prices[0]        
        for i in prices:
            if i < low:
                low = i
            elif i - low > a:
                a = i - low
        return a