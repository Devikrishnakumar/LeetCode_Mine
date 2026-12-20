class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        a=0
        for i in range(len(chars)):
            c=word.count(chars[i])
            a+=min(c,limits[i])
        return a
        