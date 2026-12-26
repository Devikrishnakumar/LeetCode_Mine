class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        a=[]
        for i in bulbs:
            if bulbs.count(i)%2!=0 and i not in a:
                a.append(i)
        return a