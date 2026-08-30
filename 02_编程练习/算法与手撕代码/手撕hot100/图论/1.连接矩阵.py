import sys
#input = sys.stdin.readline

n , m = map(int, input().split())
# 开辟到n + 1 是因为 存储节点下标 1~n 需要开辟 (n + 1) 长度的数组
edges = [[0] * (n + 1) for _ in range(n + 1)]

for i in range(1 , n + 1):
    edges[i][i] = 1 # 自己到自己可以连通

for _ in range(m):
    u ,v  = map(int, input().split())
    edges[u][v] = 1
    edges[v][u] = 1 # 如果是无向图，需要反向建边

# 打印邻接矩阵
for i in range(1 , n + 1):
    for j in range(1 , n + 1):
        print(edges[i][j] , end = " ")
    print()

nums = [1,2,5,3,2,1]

nums = map(int, input().split)