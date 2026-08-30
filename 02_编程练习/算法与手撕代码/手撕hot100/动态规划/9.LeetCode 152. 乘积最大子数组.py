class Solution:
    def solve(self, nums):
        n = len(nums)
        min_dp = [0] * n
        max_dp = [0] * n

        min_dp[0] = nums[0]
        max_dp[0] = nums[0]
        
        for i in range(1, n):
            max_dp[i] = max(nums[i], max_dp[i-1] * nums[i], min_dp[i - 1] * nums[i])
            min_dp[i] = min(nums[i], max_dp[i-1] * nums[i], min_dp[i - 1] * nums[i])
            
        return max(max_dp)
    
import random

nums = [random.randint(-10, 10) for _ in range(10)]

print(Solution().solve(nums))