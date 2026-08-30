from math import inf
from typing import List

class Solution:

    # 一维线性 dp
    def solve(self, coins: List[int], amount:int) -> int:
        # dp[i] : 凑成金额 i 的最少硬币数量

        dp = [inf] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if i >= coin:
                    dp[i] = min(dp[i], dp[i-coin]+1)
        return dp[amount] if dp[amount] != inf else -1
    
    # 二维dp
    def solve2(self, coins: List[int], amount:int) -> int:
        n = len(coins)
        # dp[i][j] 从前 i 种硬币里选，凑出金额 j 所需的最少硬币数。
        dp = [[inf] * (amount + 1) for _ in range(n + 1)]

        dp[0][0] = 0

        for i in range(1, n+1):
            for j in range(amount + 1):
                # 不选当前硬币
                dp[i][j] = dp[i-1][j]

                # 选当前硬币
                if j >= coins[i - 1]: #当前目标金额 j，至少要大于等于当前这枚硬币的面值，才有可能选它。
                    dp[i][j] = min(dp[i][j], dp[i][j-coins[i-1]] + 1)
        return dp[n][amount] if dp[n][amount] != inf else -1
    
coins = [1, 2, 5]
amount = 11
print(Solution().solve2(coins, amount))

