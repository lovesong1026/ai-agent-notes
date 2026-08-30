import sys 
from collections import deque

# 一次性读入全部整数，机考里通常比多次 input() 更稳更快
data = list(map(int, sys.stdin.buffer.read().split()))

def main():
    # 用迭代器顺序取值，避免频繁维护下标
    it = iter(data)

    # n：主序列长度
    # k：敏感模式串数量
    n = next(it)
    k = next(it)

    # 主 Token 序列
    arr = [next(it) for _ in range(n)]

    # tr：Trie / AC 自动机的转移表
    # tr[u] 是一个字典：token -> 下一个节点编号
    # 初始只放根节点 0
    tr = [{}]

    # fa：fail 指针数组
    # fa[u] 表示：当前节点继续匹配失败时，应该跳到哪个“最长可用后缀状态”
    fa = [0]

    # ms：match set，记录“哪些模式串在这个节点结束”
    # 用 bitmask 表示：第 i 位为 1，表示第 i 个模式串在这里结尾
    ms = [0]

    # ln：记录每个模式串的长度，后面匹配成功时要反推区间左端点
    ln = []

    # 读取并插入 k 个敏感模式串
    for i in range(k):
        # m：当前敏感模式串长度
        m = next(it)
        ln.append(m)

        # s 表示当前在 Trie 里的节点位置，插入新模式串时总是从根节点开始
        s = 0

        # 依次插入当前模式串的每个 token
        for _ in range(m):
            x = next(it)

            # 如果当前节点还没有 x 这条边，就新开一个节点
            if x not in tr[s]:
                tr[s][x] = len(tr)  # 新节点编号
                tr.append({})       # 新节点的转移字典
                fa.append(0)        # fail 先占位，后面 BFS 再统一计算
                ms.append(0)        # 先默认这里还不是任何模式串的结尾

            # 顺着 x 这条边继续往下插
            s = tr[s][x]

        # 当前模式串插完了，节点 s 就是它的结束位置
        ms[s] |= 1 << i

    # 构建 AC 自动机的 fail 指针
    q = deque()

    # 根节点下一层的 fail 都指向根，所以它们作为 BFS 起点入队
    for u in tr[0].values():
        q.append(u)

    # 按层 BFS，保证父节点的 fail 一定先于子节点算好
    while q:
        # 取出当前层节点 u
        u = q.popleft()

        # 继承 fail 节点上的结尾标记
        # 含义：如果当前路径的某个后缀本身也是模式串，这里也应该算命中
        ms[u] |= ms[fa[u]]

        # 枚举当前节点的所有出边
        for c, v in tr[u].items():
            # 从 u 的 fail 状态开始，找“还能接上字符 c 的最长后缀状态”
            f = fa[u]

            # 沿 fail 链一直回退，直到找到能走 c 的状态，或者退回根
            while f and c not in tr[f]:
                f = fa[f]

            # 如果找到了 c 这条边，就跳到对应节点；否则回根
            fa[v] = tr[f].get(c, 0)

            # 子节点后面还要继续扩展，所以入队
            q.append(v)

    # df：差分数组，统一记录所有敏感区间的覆盖变化
    df = [0] * (n + 1)

    # s：扫描主序列时，当前 AC 自动机所在状态
    s = 0

    # 扫描主序列，找出所有模式串出现的区间
    for i, x in enumerate(arr):
        # 当前状态接不上 x，就沿 fail 链回退，直到能接上或者回到根
        while s and x not in tr[s]:
            s = fa[s]

        # 尝试走 x 这条边；根也没有时就留在 0
        s = tr[s].get(x, 0)

        # b 是“当前这个位置结尾时，命中了哪些模式串”
        b = ms[s]

        # 当前位置可能同时是多个模式串的结尾，逐个取出这些模式串
        while b:
            # 取最低位的 1，表示取出一个命中的模式串
            lb = b & -b

            # p 是模式串编号
            p = lb.bit_length() - 1

            # 当前匹配结束在 i，结合长度反推左端点
            l = i - ln[p] + 1

            # 用差分给区间 [l, i] 打标
            df[l] += 1
            df[i + 1] -= 1

            # 删除刚处理过的那个模式串
            b -= lb

    # ans：最终答案，按位置输出“当前位置能看到多少 token”
    ans = []

    # c：差分前缀和，表示当前位置被多少个敏感区间覆盖
    c = 0

    # mn：到当前位置为止，出现过多少个普通 token
    mn = 0

    # bs：当前敏感块起点（block start）
    bs = 0

    # pre：上一位置是否在敏感块中
    pre = 0

    # 再扫一遍，根据“当前位置是否在敏感块中”计算可见数量
    for i in range(n):
        # 更新当前位置的覆盖数；c > 0 说明当前位置在某个敏感块里
        c += df[i]

        if c:
            # 从普通区切换到敏感块时，记录这个敏感块的起点
            if not pre:
                bs = i
                pre = 1

            # 敏感块中的位置能看到：
            # 1. 敏感块之前所有普通 token，共 mn 个
            # 2. 当前敏感块里从 bs 到 i 这一段，共 i - bs + 1 个
            ans.append(str(mn + i - bs + 1))
        else:
            # 当前位置是普通 token，说明已经不在敏感块里
            pre = 0

            # 普通 token 自身也计入普通可见数量
            mn += 1

            # 普通位置只能看到目前为止出现过的普通 token
            ans.append(str(mn))

    # 输出答案
    sys.stdout.write(" ".join(ans))

main()


'''
这题我分成三步做。第一步是多模式匹配，因为输入里有一个主 token 序列和多个敏感模式串，如果一个个去匹配会比较低效，所以我用了 AC 自动机。先把所有敏感模式串建成 Trie，再通过 BFS 构建 fail 指针，这样扫描主序列时就能一次性找出所有模式串的命中位置。

第二步是把所有命中的模式串转成区间。因为每个模式串一旦匹配成功，就能根据当前位置和模式串长度反推出它在主序列中的覆盖区间。一个位置可能同时命中多个模式串，所以我在节点上用位掩码记录有哪些模式串在这里结束，扫描时把这些模式串逐个取出来，统一转成敏感区间。

第三步是做区间合并和答案计算。这里我没有显式排序再 merge，而是用了差分数组，把所有敏感区间先打标，再通过前缀和判断每个位置是否处在某个敏感块中。最后再线性扫一遍，根据当前位置是在普通区域还是敏感块内部，计算它最终能看到多少 token。

一句话概括就是：AC 自动机负责高效找出所有敏感模式，差分数组负责隐式合并所有敏感区间，最后再线性统计每个位置的可见 token 数。
'''