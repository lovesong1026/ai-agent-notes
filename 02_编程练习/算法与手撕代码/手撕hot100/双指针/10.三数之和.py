
class Solution:
    def solve1(self, nums):
        ans = []
        for i in range(len(nums)-2):
            for j in range(i+1, len(nums)-1):
                for k in range(j+1, len(nums)):
                    if nums[i] + nums[j] + nums[k] == 0:
                        ans.append([nums[i] , nums[j] , nums[k]])
        return ans
    
    def solve2(self, nums):
        nums.sort()
        ans = []
        for i in range(len(nums) - 2):
            x = nums[i]
            if i > 0 and nums[i] == nums[i-1]:
                continue
            j = i + 1
            k = len(nums) - 1

            while j < k:
                sum_nums = nums[i] + nums[j] + nums[k]
                if sum_nums < 0:
                    j += 1
                elif sum_nums > 0:
                    k -= 1
                else:
                    ans.append([x, nums[j], nums[k]])

                    j += 1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1

                    k -= 1
                    while k > j and nums[k] == nums[k + 1]:
                        k -= 1
        return ans
                    


nums = [-1,0,1,2,-1,-4]
print(Solution().solve2(nums))