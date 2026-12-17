class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for value in d:
            if d[value]%2!=0:
                return False
        else:
            return True