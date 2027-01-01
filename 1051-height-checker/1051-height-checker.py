class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        a=sorted(heights)
        k=[]
        for i in range(len(heights)):
                if heights[i]!=a[i]:
                    k.append(i)
        return len(k)