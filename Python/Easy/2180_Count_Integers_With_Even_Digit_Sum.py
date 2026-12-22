class Solution:
    def countEven(self, num: int) -> int:
        c=0
        for i in range(1,num+1):
            n=i
            sum=0
            while n>0:
                d=n%10
                sum+=d
                n//=10
            if sum%2==0:
                c+=1
        return c