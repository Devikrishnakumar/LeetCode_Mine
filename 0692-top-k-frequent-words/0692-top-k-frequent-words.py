class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        d={}
        a=[]
        for i in words:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
                a.append(key)
        a.sort(key=lambda x: (-d[x], x))
        return a[:k]