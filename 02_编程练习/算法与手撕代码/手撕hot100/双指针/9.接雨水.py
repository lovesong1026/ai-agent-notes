

class Solution:

    def solve1(self, height):
        #前缀最大值 + 后缀最大值
        n = len(height)
        pre_max = [0] * n
        pre_max[0] = height[0]
        for i in range(1, n):
            pre_max[i] = max(pre_max[i-1], height[i])

        suf_max = [0] * n
        suf_max[-1] = height[-1]
        for j in range(n-2, -1, -1):
            suf_max[j] = max(suf_max[j+1], height[j])

        ans = 0
        for h, pre, suf in zip(height, pre_max, suf_max):
            ans += min(pre, suf) - h
        return ans

    def solve2(self, height):
        # 双向指针
        ans = 0
        pre_max = suf_max = 0 
        left, right = 0, len(height) - 1
        while left < right:
            pre_max = max(pre_max, height[left])
            suf_max = max(suf_max, height[right])
            if pre_max < suf_max:
                ans += pre_max - height[left]
                left += 1
            else:
                ans += suf_max - height[right]
                right -= 1
        return ans

height = [0,1,0,2,1,0,1,3,2,1,2,1]
print(Solution().solve1(height))
          