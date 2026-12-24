class Solution:
    def hasGroupsSizeX(self, deck: list[int]) -> bool:
        a=[]
        b=[]
        for i in deck:
            if i not in a:
                a.append(i)
                b.append(deck.count(i))
        for i in range(2,min(b)+1):
            c=0
            for j in b:
                if j%i==0:
                    c+=1
            if c==len(b):
                return True
        return False