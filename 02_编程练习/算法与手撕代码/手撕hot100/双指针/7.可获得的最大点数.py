


class Solution:
    def solve(self, nums, k):

        n = len(nums)
        m = n - k
        min_s = s = sum(nums[:m])

        for i in range(m, n):
            s = s + nums[i] -nums[i-m]
            min_s = min(min_s, s)

        return sum(nums) - min_s

nums = [9,7,7,9,7,7,9]
k = 7
print(Solution().solve(nums, k))