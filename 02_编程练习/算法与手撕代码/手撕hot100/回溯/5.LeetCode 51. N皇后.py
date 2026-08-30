from typing import List

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # result 用来存储所有合法棋盘
        result = []

        # board 表示当前棋盘局面，一开始什么都没放
        board = [['.'] * n for _ in range(n)]

        # col_used 记录哪些列已经放了皇后
        col_used = set()
        # main_diag_used 记录哪些主对角线已经放了皇后，主对角线用 x - y 表示
        main_diag_used = set()
        # anti_diag_used 记录哪些副对角线已经放了皇后，副对角线用 x + y 表示
        anti_diag_used = set()

        def dfs(index):
            # index 表示当前要放第几行的皇后
            if index == n:
                result.append(["".join(row) for row in board])
                return

            # 枚举当前行的每一列
            for j in range(n):
                x = index
                y = j

                # 如果当前列、主对角线、副对角线已经被占用，则不能放
                if j in col_used or x - y in main_diag_used or x + y in anti_diag_used:
                    continue

                # 放置皇后
                board[x][y] = 'Q'
                col_used.add(j)
                main_diag_used.add(x - y)
                anti_diag_used.add(x + y)

                # 继续放下一行
                dfs(index + 1)

                # 回溯，撤销当前皇后
                board[x][y] = '.'
                col_used.remove(j)
                main_diag_used.remove(x - y)
                anti_diag_used.remove(x + y)

        dfs(0)
        return result
