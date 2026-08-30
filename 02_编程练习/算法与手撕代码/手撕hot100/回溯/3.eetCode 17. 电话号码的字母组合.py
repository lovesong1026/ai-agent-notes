from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # 数字到字母的映射表
        phone_map = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }

        n = len(digits)
        ans = []
        # path 表示当前正在构造的字母组合
        path = []

        def dfs(index):
            # 所有位置都已经填完，得到一个完整组合
            if index == n:
                ans.append(''.join(path))
                return

            # 枚举当前数字可以对应的每一个字母
            for ch in phone_map[digits[index]]:
                # 选择当前字母
                path.append(ch)
                # 继续递归处理下一个位置
                dfs(index + 1)
                # 回溯，撤销选择
                path.pop()

        dfs(0)
        return ans


if __name__ == "__main__":
    digits = "23"
    print(Solution().letterCombinations(digits))