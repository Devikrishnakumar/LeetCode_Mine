class Solution:
    def largestEven(self, s: str) -> str:
        a=""
        z=len(s)
        
        if s[z-1]=="2":
            return s
        else:
            y=s.rfind("2")
            q=s[:y+1]
        if len(q)>0:
            return q
        else:
            return ""        