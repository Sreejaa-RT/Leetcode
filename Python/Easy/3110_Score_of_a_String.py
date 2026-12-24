class Solution:
    def scoreOfString(self, s: str) -> int:
        sum=0
        n=len(s)
        for i in range(1,n):
            diff=abs(ord(s[i])-ord(s[i-1]))
            sum+=diff
        return sum