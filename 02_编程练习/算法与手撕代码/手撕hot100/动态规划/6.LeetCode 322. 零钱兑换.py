from typing import List
from math import inf


class Solution:
    def solve(self, coins: List[int], amount: int) -> int:
        # dp[i]：凑出金额 i 所需的最少硬币数
        dp = [inf] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if i >= coin:
                    dp[i] = min(dp[i], dp[i-coin] + 1)
        return dp[amount] if dp[amount] != inf else -1



if __name__ == "__main__":
    coins = [1, 2, 5]
    amount = 11
    print(Solution().solve(coins, amount))