class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        leftsum=0
        mini_diff=float('inf')
        n=len(nums)
        total=sum(nums)
        ans=0
        for i in range(n):
            leftsum+=nums[i]
            left_avg=leftsum//(i+1)
            right_count=n-i+1
            if right_count==0:
                right_avg=0
            else:
                rightsum=total-leftsum
                right_avg=rightsum//right_count
            diff=abs(left_avg-right_avg)
            if diff<mini_diff:
                mini_diff=diff
                ans=i
        return ans