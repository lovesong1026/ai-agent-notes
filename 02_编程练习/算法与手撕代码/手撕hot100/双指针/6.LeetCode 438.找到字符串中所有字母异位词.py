from collections import Counter, defaultdict



class Solution:
    ## 给定两个字符串 s 和 p，找到 s 中所有 p 的 异位词 的子串，返回这些子串的起始索引。不考虑答案输出的顺序
    # 不定长
    def solve1(self, s, p):
        
        cnt = Counter(p)

        left = 0
        ans = []

        for right, c in enumerate(s):
            cnt[c] -= 1
            while cnt[c] < 0:
                cnt[s[left]] += 1
                left += 1
            if right - left + 1 == len(p):
                ans.append(left)
        return ans
    
    # 定长滑动窗口
    def solve2(self, s, p):
        cnt_p = Counter(p)
        cnt_s = Counter()

        ans = []
        for right, c in enumerate(s):
            cnt_s[c] += 1

            left = right - len(p) + 1
            if left < 0:
                continue

            if cnt_p == cnt_s:
                ans.append(left)

            cnt_s[s[left]] -= 1
        
        return ans
         

s = "cbasbcababcbasdbabacd"
p = "abc"

print(Solution().solve2(s, p))
