

class Solution:
    def solve1(self, height):
        n = len(height)

        ans = 0

        for i in range(n):
            for j in range(n-1, i, -1):
                area = (j-i) * min(height[i], height[j])

                ans = max(ans, area)

                if height[i] <= height[j]:
                    break
        return ans
    
    def solve2(self, height):
        left = 0
        right = len(height) - 1
        
        ans = 0

        while left < right:
            area = (right - left) * min(height[left], height[right])
            ans = max(ans, area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return ans
    
height = [1,8,6,2,5,4,8,3,7]
print(Solution().solve2(height))