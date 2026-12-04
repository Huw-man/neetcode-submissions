class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod = min_prod = nums[0]
        best_prod = max_prod
        for n in nums[1:]:
            max_n = max_prod * n
            min_n = min_prod * n

            max_prod = max(max_n, min_n, n)
            min_prod = min(max_n, min_n, n)

            best_prod = max(best_prod, max_prod)


        return best_prod


        