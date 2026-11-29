class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        c=Counter(words[0])
        for word in words:
            c=c&Counter(word)
        res=[]
        for char in c:
            res.extend([char]*c[char])
        return res