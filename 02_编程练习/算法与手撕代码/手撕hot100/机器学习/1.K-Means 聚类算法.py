
import numpy as np

class Solution:
    def kMeans(self, n, k, max_iter, nums):

        # 转为 numpy 数组
        points = np.array(nums, dtype = float)

        # 初始化聚类中心：直接取前 k 个点
        centers = points[:k].copy()

        # 初始化每个点所属的簇标签
        labels = np.full(n, -1, dtype=int)

        for _ in range(max_iter):

            # 第一步：计算每个点到每个中心的平方距离
            # dists[i, j] 表示第 i 个点到第 j 个中心的平方距离
            dists = np.sum((points[:, None, :] - centers[None, :, :])**2, axis=2)

            # 为每个点分配最近的簇
            new_labels = np.argmin(dists, axis=1)

            # 如果本轮没有任何标签变化，说明已经收敛
            if np.array_equal(labels, new_labels):
                break
                    
            labels = new_labels

            # 第二步：根据新标签更新每个簇的中心
            for j in range(k):
                cluster_points = points[labels == j]
                if len(cluster_points) > 0:
                    centers[j] = np.mean(cluster_points, axis=0)
                # 如果某个簇没有点，保持原中心不变
        
        # 把中心转换成固定 4 位小数的字符串
        centers_str = [[f"{x:.4f}", f"{y:.4f}"] for x, y in centers]
        return centers_str, labels.tolist()

n = 4 
k = 2 
max_iter = 100
nums = [[1.0,1.0],[1.5,2.0],[5.0,8.0],[8.0, 8.0]]

print(Solution().kMeans(n, k, max_iter, nums))