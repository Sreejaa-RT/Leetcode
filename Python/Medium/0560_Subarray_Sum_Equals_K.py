class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_count={0:1}
        current_sum=0
        c=0
        for i in nums:
            current_sum+=i
            needed=current_sum-k
            if needed in prefix_count:
                c+=prefix_count[needed]
            prefix_count[current_sum]=prefix_count.get(current_sum,0)+1
        return c