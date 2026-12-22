# # ===== Question =====
# 給你一個字串 s 跟常數 k，現在要刪除字元，讓 s 剩下的字元是相異的
# 問最少需要刪除多少次

# ===== Thoughts =====
# 這題直接去算每個字元出現的數量，因為要算最小刪除次數，所以直接挑出現最少次的先刪除
# 因此就先算字元出現次數(counter)，然後再逆向排序並依需要移除的數量取總和就可以了

# Method - Sort
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        return sum(sorted(count.values(), reverse = True)[k:])
