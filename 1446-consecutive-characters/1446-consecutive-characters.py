class Solution:
    def maxPower(self, s: str) -> int:
        a=1
        b=1
        for i in range(1,len(s)):
            if s[i]==s[i-1]:
                a+=1
                b=max(a,b)
            else:
                a=1
        return b