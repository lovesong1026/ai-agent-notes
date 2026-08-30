from typing import List

class Solution:
    def quickSort(self, nums: List[int], l: int, r: int) ->None:

        #终止递归条件
        if l >= r:
            return

        x = nums[r]

        i = l
        for j in range(l, r): #不包含 r
            if nums[j] <= x:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
        
        nums[i], nums[r] = nums[r], nums[i]

        self.quickSort(nums, l, i-1)
        self.quickSort(nums, i+1, r)

nums = [3,1,7,2,4,5]
l = 0
r = 5

Solution().quickSort(nums, l, r)
print(nums)


