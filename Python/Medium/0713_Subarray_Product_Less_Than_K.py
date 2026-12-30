class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k<=1:
            return 0
        left=0
        curr=1
        c=0
        for right in range(len(nums)):
            curr*=nums[right]
            while curr>=k and left<=right:
                curr//=nums[left]
                left+=1
            c+=right-left+1
        return c