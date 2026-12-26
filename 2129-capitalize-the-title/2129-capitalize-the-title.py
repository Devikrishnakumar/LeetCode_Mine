class Solution:
    def capitalizeTitle(self, title: str) -> str:
        a=title.split()
        b=[]
        for i in a:
            if len(i)<=2:
                b.append(i.lower())
            else:
                b.append(i.capitalize())
        return " ".join(b)