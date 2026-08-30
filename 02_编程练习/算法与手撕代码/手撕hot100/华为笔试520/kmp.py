def kmp_find_all(text, pattern):
    """
    在 text 中查找 pattern 的所有出现区间。
    text 和 pattern 都可以是 list[int] 或 list[str]。

    返回：
        [(start, end), ...]
    """
    n = len(text)
    m = len(pattern)

    if m == 0 or m > n:
        return []

    # 1. 构造 lps 数组
    # lps[i] 表示 pattern[0:i+1] 的最长相等前后缀长度
    lps = [0] * m
    j = 0

    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]

        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j

    # 2. 在 text 中匹配 pattern
    res = []
    j = 0

    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = lps[j - 1]

        if text[i] == pattern[j]:
            j += 1

        if j == m:
            start = i - m + 1
            end = i
            res.append((start, end))

            # 继续寻找下一个匹配，允许重叠匹配
            j = lps[j - 1]

    return res



text = [1,2,1,2,3,1,2,2,1,4,5,7,6,45,763,2]
pattern = [1,2,1]
print(kmp_find_all(text, pattern))