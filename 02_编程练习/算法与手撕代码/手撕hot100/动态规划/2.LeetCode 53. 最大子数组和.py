from math import inf


class Solution:
    def solve(self, nums):
        n = len(nums)
        pre = [0] * (n+1)

        for i in range(n):
            pre[i + 1] = pre[i] + nums[i]
        
        ans = -inf
        min_pre = 0

        for i in range(1, n+1):
            ans = max(ans, pre[i]-min_pre)
            min_pre = min(min_pre, pre[i])
        return ans
    
    def solve2(self, nums):
        pre = 0
        min_pre = 0
        ans = -inf

        for x in nums:
            pre += x
            ans = max(ans, pre-min_pre)
            min_pre = min(min_pre, pre)
        return ans
    
    def solve3(self, nums):
        # 动态规划
        # dp[i] 表示以 nums[i] 结尾的最大子数组和
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]

        for i in range(1, n):
            dp[i] = max(nums[i], dp[i-1] + nums[i])
        
        return max(dp)
        