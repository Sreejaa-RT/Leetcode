class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        remainder_count={0:1}
        current_sum=0
        count=0
        for i in nums:
            current_sum+=i
            remainder=current_sum%k
            if remainder in remainder_count:
                count+=remainder_count[remainder]
            remainder_count[remainder]=remainder_count.get(remainder,0)+1
        return count