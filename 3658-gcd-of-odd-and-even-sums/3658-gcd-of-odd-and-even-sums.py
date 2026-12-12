class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        even=(1+n)*n
        odd=n*n
        return math.gcd(even,odd)