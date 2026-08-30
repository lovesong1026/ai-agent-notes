class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # n = len(s)
        # if n == 0:
        #     return 0

        # dp = [0] * n
        # dp[0] = 0 # 第一个位置不管是什么括号，都不可能合法。

        # for i in range(1, n):
        #     if s[i] == '(':
        #         dp[i] = 0
        #     else:
        #         # 形如 ...(...) 的结构
        #         inner_length = dp[i - 1]
        #         j = i - inner_length - 1

        #         if j < 0 or s[j] == ')':
        #             continue

        #         if j - 1 >= 0:
        #             dp[i] = dp[i - 1] + 2 + dp[i - dp[i - 1] - 2]
        #         else:
        #             dp[i] = dp[i - 1] + 2

        # return max(dp)
        pass