class Solution:
    def solve1(self, candidates, target):
        ans = []
        path = []

        # 设当前枚举到 candidates[i]，剩余要选的元素之和为 left
        def dfs(i, left):
            if left == 0:
                ans.append(path.copy())
                return
            
            if i == len(candidates) or left < 0:
                return
            
            # 选
            path.append(candidates[i])
            dfs(i, left - candidates[i])

            # 回溯
            path.pop()

            # 不选
            dfs(i + 1, left)
        
        dfs(0, target)
        return ans

    def solve2(self, candidates, target):
        ans = []
        path = []

        # 设当前枚举到 candidates[i]，剩余要选的元素之和为 left
        def dfs(i, left):
            if left == 0:
                ans.append(path.copy())
                return
            
            if i == len(candidates) or left < 0:
                return
            
            # 不选
            dfs(i+1, left)

            # 选
            path.append(candidates[i])
            dfs(i, left - candidates[i])
            path.pop()
        
        dfs(0, target)
        return ans
    
    def solve3():
        #完全背包
        pass

candidates = [2,3,6,7]
target = 7
print(Solution().solve2(candidates, target))

