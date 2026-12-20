class Solution:
    def maxScore(self, s: str) -> int:
        k=[]
        for i in range(len(s)-1):
            a=s[:i+1]
            b=s[i+1:]
            z=a.count("0")+b.count("1")
            k.append(z)
        return max(k)