# ===== Question =====
# 你一個字串 s 和字串陣列 words。
# 從 words[0] 開始依序拼接前 k 個完整字串（k ≥ 1），不能跳過或截斷任何字串。
# 如果存在某個 k 使拼接結果恰好等於 s，則回傳 True，否則回傳 False。

# ===== Thoughts =====
# 題目原本沒有明顯提到不能截斷字串，這邊要注意一下
# 這題可以直接使用 two pointer 逐一比對 s 能不能被完整的 word 組起來 

# Method - Two pointer
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        head = 0
        n = len(s)

        for word in words:
            for c in word:
                if head >= n or s[head] != c:
                    return False
                head += 1
            if head >= n:
                break
        
        return head >= n
