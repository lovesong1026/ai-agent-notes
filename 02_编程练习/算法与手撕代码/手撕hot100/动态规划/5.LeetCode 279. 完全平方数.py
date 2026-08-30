from math import inf
class Solution:
    def solve(self, n):
        # dp[i] 表示：凑出数字 i 所需的最少完全平方数个数
        dp = [inf] * (n+1)
        dp[0] = 0

        for i in range(1, n+1):
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1
        return dp[n]
    
