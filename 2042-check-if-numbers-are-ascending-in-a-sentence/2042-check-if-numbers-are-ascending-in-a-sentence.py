class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        a=[]
        for i in s.split():
            if i.isdigit():
                a.append(i)
        for i in range(len(a)-1):
            if int(a[i])>=int(a[i+1]):
                return False
        return True