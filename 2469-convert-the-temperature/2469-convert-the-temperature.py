class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        a=[]
        k=celsius+273.15
        f=celsius*1.80+32.00
        a.append(k)
        a.append(f)
        return a
        