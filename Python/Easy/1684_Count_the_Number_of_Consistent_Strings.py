class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        s=set(allowed)
        c=0
        for word in words:
            flag=True
            for char in word:
                if char not in s:
                    flag=False
            if flag:
                c+=1
        return c