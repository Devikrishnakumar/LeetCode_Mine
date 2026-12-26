class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        if word.isupper():
            return True
        else:
            if word.islower():
                return True
            else:
                word=list(word)
                if(''.join(word[1:])).islower():
                    return True
                else:
                    return False