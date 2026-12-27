class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        prefix={0:-1}
        current_sum=0
        maxi=0
        for i in range(len(nums)):
            if nums[i]==0:
                current_sum-=1
            else:
                current_sum+=1
            if current_sum in prefix:
                length=i-prefix[current_sum]
                maxi=max(length,maxi)
            else:
                prefix[current_sum]=i
        return maxi