class Solution:
    def numberOfCuts(self, n: int) -> int:
        if n!=1:
            if n%2==0:
                n=n//2
                return n
            else:
                return n
        else:
            return 0