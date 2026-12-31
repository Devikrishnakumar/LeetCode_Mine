class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        d={}
        k=len(s)
        for i in s:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
            if key==letter:
                return (value*100)//k
        return 0