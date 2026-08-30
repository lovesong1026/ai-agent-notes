from typing import List


class Solution:
    def solve(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        
        target = total // 2
        n = len(nums)

        # dp[i][j]表示：从前i个数里选，能不能凑出和为j
        dp = [[False] * (target + 1) for _ in range(n + 1)]
        dp[0][0] = True

        for i in range(1, n + 1):
            for j in range(target + 1):
                # 不选nums[i-1]
                dp[i][j] = dp[i-1][j]

                # 选nums[i-1]
                if j >= nums[i - 1]:
                    dp[i][j] = dp[i][j] or dp[i -1][j - nums[i - 1]]

        return dp[n][target]