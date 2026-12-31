class Solution:
    def clearDigits(self, s: str) -> str:
        res=""
        for ch in s:
            if ch.isdigit():
                res=res[:-1]
            else:
                res+=ch

        return res