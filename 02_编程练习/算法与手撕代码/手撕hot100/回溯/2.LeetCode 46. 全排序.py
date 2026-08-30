
class Solution:
    def solve(self, nums):
        n = len(nums)
        path = []
        on_path = [False] * n
        ans = []

        def dfs(i):
            if i == n:
                ans.append(path.copy())
                return
            
            for j, on in enumerate(on_path):
                if not on:
                    path.append(nums[j])
                    on_path[j] = True

                    dfs(i+1)

                    path.pop()
                    on_path[j] = False
        dfs(0)
        return ans


if __name__ == "__main__":
    nums = [1,2,3]
    print(Solution().solve(nums))