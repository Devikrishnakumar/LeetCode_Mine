class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        a=[]
        b=max(candies)
        for i in range(len(candies)):
            if (candies[i]+extraCandies)>=b:
                a.append(True)
            else:
                a.append(False)
        return a