from typing import List

class Solution:
    def partition(self, n:int, nums: List[int])-> None:
        i = 0
        for j in range(len(nums)): 
            if nums[j] <= n:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1

n = 4
nums = [3, 1, 7, 4, 5]
Solution().partition(n, nums)
print(nums)