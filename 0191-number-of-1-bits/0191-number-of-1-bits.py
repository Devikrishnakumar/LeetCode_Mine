class Solution:
    def hammingWeight(self, n: int) -> int:
        a=bin(n)[2:]
        c=""
        for i in a:
            if i=="1":
                c+=i
        return c.count("1")