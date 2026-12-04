class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        s=""
        f=0 
        for i in range(len(word)):
            if word[i]==ch:
                f=1
                return word[i:0:-1]+word[0]+word[i+1:len(word):1]
        if f==0:
            return word
            
      