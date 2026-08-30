#给定一个字符串 s，请你找出其中不含有重复字符的 最长子串 的长度

from collections import defaultdict

class Solution:
    def a(self, s: str) -> int:

        cnt = defaultdict(int)

        left = 0
        ans = 0

        for right, c in enumerate(s):
            cnt[c] += 1
            while cnt[c] > 1:
                cnt[s[left]] -= 1
                left += 1
            
            ans = max(ans, right-left+1)
        return ans

s = "abaudaujbfaf"
print(Solution().a(s))
        