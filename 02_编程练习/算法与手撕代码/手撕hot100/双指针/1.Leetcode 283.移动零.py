# 给定一个数组nums，将所有 0 原地的移动到数组的末尾，同时保持非零元素的相对顺序。

from typing import List
import sys

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        i = 0
        for j in range(len(nums)):
            if nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1


if __name__ == "__main__":
    nums = [1,3,2,0,4,2,0,3]
    Solution().moveZeroes(nums)
    print(nums)

