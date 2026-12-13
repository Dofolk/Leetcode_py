# ===== Question =====
# 給你一個字串 s，偶數索引為小寫英文字母，奇數索引為數字。
# 將每個數字替換成其前一個字母在字母表中往後移動該數字步數的字母，例如 a2 會變成 ac。
# 回傳替換完所有數字後的字串。

# ===== Thoughts =====
# 遊戲規則是先出現一個字元再出現一個 0 ~ 9 的數字
# 在格式固定的狀況下，直接對字串做單次遍歷，遇到數字位置實在更新一次就好

# Method - Two Pointer with DP Concept
class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = []
        for idx, c in enumerate(s):
            if idx & 1:
                ans.append( chr(ord(s[idx - 1]) + int(c)) )
            else:
                ans.append(c)
        return ''.join(ans)
