class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        d={}
        for i in word1:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        t={}
        for i in word2:
            if i in t:
                t[i]+=1
            else:
                t[i]=1
        for i in "abcdefghijklmnopqrstuvwxyz":
            diff=abs(d.get(i,0)-t.get(i,0))
            if diff>3:
                return False
        return True