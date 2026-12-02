class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        count=[]
        for i in s:
            count.append(s.count(i))
        return (len(set(count)))==1