# ===== Question =====
# 給你一個陣列 lights 代表道路，若 lights[i] = v > 0，表示該處的路燈能照亮自身及左右各 v 格，0 則代表沒有可用的路燈。
# 你可以在任意位置增設路燈，每盞新路燈只能照亮自身及左右各一格。
# 回傳讓整條道路都被照亮所需的最少新增路燈數量。

# ===== Thoughts =====
# 這題可以轉換成區間覆蓋問題，第一個想法就是用差分陣列來記錄每一個燈可以覆蓋的起點跟終點分別在哪裡
# 然後再去計算每個位置有多少燈光，然後計算連續幾個無燈光的位置多長有幾個，然後再去補燈
# 補的方式是 +2 後再整數除 3，因為 123 都要補 1 個燈，456 -> 2，所以可以 +2 除 3 比較方便計算，把整數 mod 差額補齊
# 除了作出差分陣列之外，也可以做燈光區間的紀錄，遇到燈光時就在燈光開頭位置紀錄這次燈光最後面能 cover 到哪
# 接下來在每個位置都跑一遍就可以知道每個位置有沒有遇到下一個燈光 cover 的區間

# Method 1 - Prefix Sum
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        for i, v in enumerate(lights):
            if v == 0:
                continue
            j = max(0, i - v)
            lights[i], lights[j] = 0, max(lights[j], i + v + 1)

        prev = 0
        count = 0
        for i, v in enumerate(lights):
            if v > prev:
                count += max(0, i - prev + 2) // 3
                prev = v

        return count + max(0, n - prev + 2) // 3

# Method 2 - Prefix Sum with Difference Array
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        for idx, light in enumerate(lights):
            if light:
                diff[max(0, idx - light)] += light
                diff[min(n, idx + light + 1)] -= light
        
        diff.pop()
        ans = curr = count = 0
        for d in diff:
            curr += d
            if curr != 0:
                ans += (count + 2) // 3
                count = -1
            count += 1
        
        return ans + (count + 2) // 3
