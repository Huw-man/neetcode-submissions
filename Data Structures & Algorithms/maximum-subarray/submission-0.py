class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_global = float('-inf')
        cur_sum = 0
        for n in nums:
            cur_sum = max(n, cur_sum + n)
            max_global = max(max_global, cur_sum)
        
        return max_global
        


