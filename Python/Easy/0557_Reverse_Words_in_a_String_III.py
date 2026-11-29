class Solution:
    def reverseWords(self, s: str) -> str:
        words=s.split()
        res=[]
        for i in words:
            res.append(i[::-1])
        return " ".join(res)