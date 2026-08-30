
class Solution:
    def solve(self, nums):
        n = len(nums)

        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        
        # dp[i] 表示“前 i 间房的最大金额”

        dp = [0] * (n+1)
        dp[0] = 0
        dp[1] = nums[0]

        for i in range(2, n+1):
            dp[i] = max(dp[i-1], dp[i-2] + nums[i-1])
        return dp[n]
    
print(Solution().solve(nums=[2,7,9,3,1]))