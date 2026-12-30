# ===== Question =====
# 給你一個字串陣列 arr 和整數 k。
# 按照原本的排列順序，找出在整個陣列中恰好出現一次的字串。
# 回傳其中第 k 個字串，若不足 k 個則回傳空字串 ""。

# ===== Thoughts =====
# 這題就先算每個字串出現的次數，接著再對原本的 arr 做確認
# 確認是不是剛好第 k 個，是就回傳當下的字串
# 如果在確認的過程都沒找到第 k 個就直接回傳空字串

# Method - Count
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)
        
        curr = 0
        for s in arr:
            if count[s] == 1:
                curr += 1
                if curr == k:
                    return s
        
        return ""
