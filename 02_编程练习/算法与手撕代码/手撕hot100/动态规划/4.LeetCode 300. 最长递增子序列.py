from typing import List

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)
    

    #二分查找，闭区间
    def binary_search(self, tails: List[int], target: int) -> int:
        left = 0
        right = len(tails)-1

        # 找到第一个 >= target 的位置
        while left <= right:
            mid = (left + right) // 2
            if tails[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return left
    def lengthOfLIS2(self, nums: List[int]) -> int:
        tails = []

        for x in nums:
            pos = self.binary_search(tails, x)
            if pos == len(tails):
                tails.append(x)
            else:
                tails[pos] = x
        return len(tails)


nums = [10,9,2,5,3,7,101,18]