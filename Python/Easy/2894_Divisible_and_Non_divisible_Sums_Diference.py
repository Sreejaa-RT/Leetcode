class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        sum=0
        s=0
        for i in range(1,n+1):
            if i%m!=0:
                sum+=i
            if i%m==0:
                s+=i
        diff=sum-s
        return diff