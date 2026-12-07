class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        b=[]
        for i in sentences:
            a=i.split(" ")
            b.append(len(a))
        return max(b)

        