from typing import List

class Solution:
    def solve1(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        path = []

        def dfs(i:int)->None:
            # 遍历完所有元素，记录当前子集
            if i == n :
                ans.append(path.copy())
                return
            # 分支1：不选当前元素
            dfs(i + 1)
            # 分支2：选中当前元素
            path.append(nums[i])
            dfs(i + 1)
            path.pop() # 回溯撤销选择
            
        dfs(0)
        return ans
    
    def solve2(self, nums: List[int]) -> List[List[int]]:
        # res 用来存储所有子集
        res = []
        # curr 表示当前正在构造的子集状态
        curr = []
        n = len(nums)

        def dfs(index):
            # 当 index 走到 n，说明所有数字都已经考虑完，得到一个完整子集
            if index == n:
                res.append(curr[:])
                return

            # 选择 nums[index]，继续往下一层递归
            curr.append(nums[index])
            dfs(index + 1)

            # 回溯，撤销选择
            curr.pop()

            # 不选择 nums[index]，继续往下一层递归
            dfs(index + 1)

        dfs(0)
        return res
    
if __name__ == "__main__":
    nums = [1,2,3]
    print(Solution().solve1(nums))