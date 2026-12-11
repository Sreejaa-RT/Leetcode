class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        f=nums[:n]
        sec=nums[n:]
        res=[]
        for i in range(n):
            res.append(f[i])
            res.append(sec[i])
        return res