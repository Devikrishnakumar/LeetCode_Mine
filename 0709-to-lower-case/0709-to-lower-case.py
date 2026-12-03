class Solution:
    def toLowerCase(self, s: str) -> str:
        a=""
        for i in s:
            if i.upper():
                a+=i.lower()
        return a
        