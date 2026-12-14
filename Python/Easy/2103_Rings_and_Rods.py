class Solution:
    def countPoints(self, rings: str) -> int:
        s=[set() for i in range(10)]
        for i in range(0,len(rings),2):
            color=rings[i]
            rod=int(rings[i+1])
            s[rod].add(color)
        c=0
        for i in range(10):
            if len(s[i])==3:
                c+=1
        return c