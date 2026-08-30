import sys

dat = sys.stdin.read().strip().split()

it = iter(dat)
n = int(next(it))
b = int(next(it))
t = int(next(it))

dp = {(0,0) : 0.0}

for _ in range(n):
    w = float(next(it))
    r = float(next(it))
    c = int(next(it))
    x = int(next(it))
    
    ops = [
        (0, 0, w*r),
        (c, x, w*r*0.6),
        (3*c ,2*x ,0.2*r*w),
        (6*c, 3*x, 0.0)
    ]
    
    nd = {}
    for (cb,ct),val in dp.items():
        for cc ,xx ,add in ops:
            nb = cb + cc 
            nt = ct + xx
            if nb <= b and nt <=t :
                nv = val + add 
                key = (nb,nt)
                if key not in nd or nv < nd[key]:
                    nd[key] = nv
    dp = nd
    
ans = min(dp.values())
print(f"{ans:.6f}") 


#思路：
'''

我会把它抽象成一个二维费用分组背包。因为每个数据源都有 4 个清洗等级可以选，
但每个数据源最终只能选一个等级，所以它是“分组背包”；同时题目又限制
总预算和总算力，所以是“二维费用”。

我的做法是动态规划。状态表示为：处理到前几个数据源时，在当前预算和算力
使用情况下面，最小能达到多少加权污染率。转移时，我枚举当前数据源的 4 
个清洗方案，再去接前面所有可行状态，只要新的预算和算力不超限制，就更
新新的最优污染率。

因为同一个数据源只能选一次，所以每处理一个数据源，我都从上一轮状态转移
到下一轮状态，不能原地更新，否则会重复选同一个数据源。最后所有数据源处
理完后，在所有合法状态里取污染率最小的那个就是答案。
'''