# ===== Question =====
# 給你一個長度為 n 的小寫英文字串 s，從左右兩端往中間比較對稱位置的字元。
# 回傳第一對相同字元的左側索引，也就是滿足 s[i] == s[n - 1 - i] 的最小 i。
# 若 n 是奇數，中間字元和自己相同也算；若找不到相同字元，就回傳 -1。

# ===== Thoughts =====
# 這題直接做比對就可以了，透過左右去逐一比較就行了
# 整個巷內縮，並且超過一半的時候就直接終止比對，這邊要留意長度的奇偶性

# Method - Directly Compare
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for idx in range(n // 2 + n % 2):
            if s[idx] == s[n - idx - 1]:
                return idx
        return -1

# Method - Directly Compare
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        ans = 0
        for idx in range(len(s) - 1, -1, -1):
            if s[ans] == s[idx]:
                return ans
            ans += 1
        return -1
