class Solution:
    def countMonobit(self, n: int) -> int:
        c=[]
        if n==1:
            return 2
        while n!=0:
            t=n%2
            c.append(t)
            n=n//2
        c.reverse()
        if sum(c)==len(c):
            return len(c)+1
        else:
            return len(c)