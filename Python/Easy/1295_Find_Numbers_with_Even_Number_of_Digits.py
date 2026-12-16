class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        s=0
        for n in nums:
            c=0
            while n>0:
                d=n%10
                c+=1
                n//=10
            if c%2==0:
                s+=1
        return s