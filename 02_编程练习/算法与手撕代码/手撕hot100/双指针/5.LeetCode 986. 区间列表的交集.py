from typing import List

class Solution:
    def solve(self, fisrtList, secondList):
        i = j = 0
        ans = []

        while i < len(firstList) and j < len(secondList):
            a1, a2 = firstList[i]
            b1, b2 = secondList[j]

            left = max(a1, b1)
            right = min(a2, b2)

            if left <= right:
                ans.append([left, right])

            if a2 < b2:
                i += 1
            else:
                j += 1
        return ans

firstList = [[2,3]]
secondList = [[1, 4], [5, 9]]
print(Solution().solve(firstList, secondList))