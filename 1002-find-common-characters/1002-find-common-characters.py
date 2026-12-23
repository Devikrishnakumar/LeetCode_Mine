class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        c=Counter(words[0])
        for i in words[1:]:
            c&=Counter(i)
        return list(c.elements())
