# ===== Question =====
# 給你一個二維矩陣 grid，其中 1 代表肥沃土地，0 代表貧瘠土地。
# 金字塔必須完全由 1 組成，高度至少為 2，從頂點往下或往上每層向左右各擴展一格，寬度依序為 1、3、5、7...。
# 回傳矩陣中所有正金字塔與倒金字塔的總數，不同高度或位置皆分別計算，允許重疊。LeetCode

# ===== Thoughts =====
# 這邊可以先注意到金字塔最小的單位就是 1上3下 或是 3上1下 的形式
# 因為金字塔上下翻轉之後可以做到鏡射的模樣，所以這邊就是固定一種計算方法，1上3下 或是 3上1下 都可
# 然後就是對著整個圖先找一次，接著在把整個圖翻轉之後再找一次(達成鏡射金字塔的尋找)
# 尋找的方法就是可以用 dp 的概念來做，每次做的時候就往前一層找看看當下的 1 是不是左上、正上跟右上也是 1
# 然後一層一層掃一遍就可以了
# 這邊可以透過 bit 的操作來加快計算的速度，bit 這邊就是跟剛剛的方向不一樣，是由 1 開頭往下找的
# 對於每一層做左移一格以及右移一格來確認是不是可以做成 1 -> 3 的小金字塔

# Method - DP
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(G):
            n = len(G[0])
            ans, prev = 0, [0] * n
            for row in G:
                curr = row[:]
                for idx in range(1, n - 1):
                    if row[idx]:
                        top = min(prev[idx - 1], prev[idx], prev[idx + 1])
                        curr[idx] += top
                        ans += top
                prev = curr
            return ans
        
        return count(grid) + count(grid[::-1])

# Method - DP with bit manipulation
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        if len(grid) < 2 or len(grid[0]) < 3:
            return 0
        
        masks = [int("".join(map(str, row)), 2) for row in grid]
        bit_count = int.bit_count

        def count(G):
            ans = 0
            while len(G) > 1:
                G = [a & b & (b << 1) & (b >> 1) for a, b in zip(G, G[1:])]
                s = sum(map(bit_count, G))
                if not s:
                    break
                ans += s
            return ans
        
        return count(masks) + count(masks[::-1])
