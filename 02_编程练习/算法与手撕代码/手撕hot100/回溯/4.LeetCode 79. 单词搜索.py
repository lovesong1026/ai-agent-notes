from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        used = [[False] * cols for _ in range(rows)]

        # 四个方向：右、下、左、上
        dx = [0, 1, 0, -1]
        dy = [1, 0, -1, 0]

        def dfs(x, y, k):
            # 如果已经匹配完整个单词，说明搜索成功
            if k == len(word):
                return True

            # 剪枝：坐标越界，直接失败
            if x < 0 or x >= rows or y < 0 or y >= cols:
                return False

            # 剪枝：同一条路径中不能重复使用同一个单元格
            if used[x][y]:
                return False

            # 剪枝：当前字符不匹配，直接失败
            if board[x][y] != word[k]:
                return False

            # 标记当前单元格已经使用
            used[x][y] = True

            # 向上下左右四个方向继续搜索下一个字符
            for d in range(4):
                newx = x + dx[d]
                newy = y + dy[d]
                if dfs(newx, newy, k + 1):
                    return True

            # 回溯，恢复当前单元格状态
            used[x][y] = False
            return False

        # 枚举每个单元格作为搜索起点
        for i in range(rows):
            for j in range(cols):
                if dfs(i, j, 0):
                    return True

        return False

if __name__ == "__main__":
    board = [['A','B','C','E'],['S','F','C','S'],['A','D','E','E']]
    word = "ABCCED"
    print(Solution().exist(board, word))