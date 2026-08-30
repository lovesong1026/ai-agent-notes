class Solution:
    def solve1(self, n):
        path = []
        ans = []

        def check(path):
            cnt = 0
            for ch in path:
                if ch == '(':
                    cnt += 1
                else:
                    cnt -= 1
                
                if cnt < 0:
                    return False
            return cnt == 0
        
        def dfs(index):
            if index == 2*n:
                if check(path):
                    ans.append(''.join(path))

                return
            
            path.append('(')
            dfs(index + 1)
            path.pop()

            path.append(')')
            dfs(index + 1)
            path.pop()
        
        dfs(0)
        return ans
    

    def generateParenthesis(self, n):
        # res 用于存放所有有效的括号组合
        res = []
        # curr 表示当前正在构造的括号序列
        curr = []


        # 表示：当前已经放了 index 个字符，且还有 cnt 个左括号没有被匹配。
        def dfs(index, cnt):
            # 如果已经构造了 2 * n 个字符
            if index == 2 * n:
                # 只有未匹配的左括号数量为 0，才是合法括号序列
                if cnt == 0:
                    res.append("".join(curr))
                return

            # 添加左括号，未匹配的左括号数量加 1
            curr.append("(")
            dfs(index + 1, cnt + 1)
            curr.pop()

            # 只有当前存在未匹配的左括号时，才可以添加右括号
            if cnt > 0:
                curr.append(")")
                dfs(index + 1, cnt - 1)
                curr.pop()

        # 从第 0 个位置开始搜索，初始未匹配左括号数量为 0
        dfs(0, 0)
        return res