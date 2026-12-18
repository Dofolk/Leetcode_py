# ===== Question =====
# 給你兩個等長的整數陣列 nums、cost 和整數 k，可以將 nums 切成任意數量的連續非空子陣列。
# 第 i 段（從 1 開始）的範圍若為 [l, r]，其成本為 (sum(nums[0:r+1]) + k * i) * sum(cost[l:r+1])。
# 回傳所有切割方式中，各段成本加總的最小值。

# ===== Thoughts =====
# 題目限制不大，可以直接暴力尋找，尋找的方法可以用 DP 來記錄
# prefix 用來記錄 nums，快速處理 sum nums 那邊；suffix 用來記錄 cost，快速處理 sum cost 那塊
# 然後用 dp 來記錄每個位置前，最佳的切分方式最低 cost 是多少，整個遍尋一遍
# 將 DP 狀態轉移公式轉換成直線方程式 y = mx + b，求最小值就等同於尋找最低的直線。
# 利用後綴和遞減的特性，保證新加入的直線斜率嚴格遞減。
# 透過計算直線交點，移除永遠不可能成為最優解的直線。
# 利用前綴和遞增的特性，讓 head 只需向右移動即可找到最優解。

# Method - DP
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0, *(accumulate(nums))]
        suffix = [*accumulate(cost[::-1])][::-1]

        dp = [0] * (n + 1)
        for jdx in range(1, n + 1):
            curr = inf
            for idx in range(jdx):
                curr = min(curr, dp[idx] + (prefix[jdx] - prefix[idx] + k) * suffix[idx])
            dp[jdx] = curr
        
        return dp[n]

# Method 2 - Mathematics Slope Optimization
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0, *(accumulate(nums))]
        suffix = [*accumulate(cost[::-1])][::-1]

        hull, head, dp = [], 0, 0

        for idx in range(n):
            m, b, start_x = suffix[idx], dp + (k - prefix[idx]) * suffix[idx], 0
            
            while hull:
                start_x = -((hull[-1][2] - b) // (hull[-1][1] - m))
                if start_x > hull[-1][0]:
                    break
                hull.pop()
                
            hull.append((start_x, m, b))
            
            x = prefix[idx + 1]
            while head + 1 < len(hull) and hull[head + 1][0] <= x:
                head += 1
            
            _, m, b = hull[head]
            dp = m * x + b
        
        return dp
