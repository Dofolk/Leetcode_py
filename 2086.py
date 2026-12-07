from heapq import *
inf = float('inf')
# ===== Question =====
# 給你一個字串，H 代表倉鼠，. 代表空位，食物桶只能放在空位上。
# 每隻倉鼠只要左邊或右邊緊鄰一個食物桶就能吃到，所以在 H.H 的中間放一個桶就能同時餵到兩隻。
# 請回傳餵到所有倉鼠所需的最少食物桶數量，如果無法餵到全部就回傳 -1。

# ===== Thoughts =====
# 這題可以先想一下無法完全餵食的狀況有哪些
# 連續至少出現 3 個 H，保證中間的沒有食物能吃；開頭跟結尾連續 2 個 H，也會導致最頭跟最尾沒得吃
# 最後一個狀況就是單一個 H，這就是沒什麼好說的，排除有問題的狀況之後就可以開始來計算需要的數量
# 計算 H 的數量是最基本需要的食物數量，然後 H.H 可以減免掉一個需求量(可以歸納法)

# Method - Greedy
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return (
            -1
            if "HHH" in hamsters
            or hamsters.endswith("HH")
            or hamsters.startswith("HH")
            or hamsters == "H"
            else hamsters.count("H") - hamsters.count("H.H")
        )
