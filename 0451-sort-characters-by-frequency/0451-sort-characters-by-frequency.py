class Solution:
    def frequencySort(self, s: str) -> str:
        d={}
        a=[]
        for i in s:
            d[i]=d.get(i,0)+1
        for key, value in d.items():
            a.append(key)   
            a.sort(key=d.get, reverse=True)
        ans = ""
        for i in a:
            ans = ans + (i * d[i])
        return ans