class Solution:
    def mirrorDistance(self, n: int) -> int:
        s=str(n)
        a=s[::-1]
        return abs(int(a)-n)