class Solution:
    def canAliceWin(self, n: int) -> bool:
        if ((n>=10 and n<=18)or(n>=27 and n<=33)or(n>=40 and n<=44)or n>=49):
            return True
        else:
            return False