class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        ch="aeiou"
        c=0
        for i in range(k):
            if s[i] in ch:
                c+=1
        maxi=c
        for i in range(k,len(s)):
            if s[i-k] in ch:
                c-=1
            if s[i] in ch:
                c+=1
            maxi=max(maxi,c)
        return c