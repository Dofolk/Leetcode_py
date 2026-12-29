# ===== Question =====
# 給你一個包含 n 個節點的有向無環圖（DAG）及分數陣列 score，每條邊 [u, v] 代表 u 必須排在 v 前面。
# 每個節點的收益為自身分數乘以排列位置（從 1 開始），所有節點的收益相加即為總收益。
# 回傳所有合法拓樸排序中能得到的最大總收益。
# 題目限制最多22個點

# ===== Thoughts =====
# 因題目給的限制低，所以可以枚舉所有可能的排序之後來看看每個排序的收益是多少
# 所以就可以先做出拓樸排序的圖出來，先確認好每個點的先備條件都有哪些
# 然後就是用 bitmask 的方式來記錄選那些點組成目標組合，並計算該組合的收益是多少
# 再用 dp 的方式來看 dp[set] = max(dp[set], dp[set - 新點] + 新點 * 分數)

# Method 1 - Bitmask DP
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prev = [0] * n
        for u, v in edges:
            prev[v] |= (1 << u)
        
        nodes = [
            (1 << v, prev[v], score[v]) for v in range(n)
        ]
        
        dp = [-1] * (1 << n)
        dp[0] = 0

        for select, profit in enumerate(dp):
            if profit == -1:
                continue

            # pos: 新加進來的點它的位置在哪裡，計算收益用的
            pos = select.bit_count() + 1
            for node_bit, need_prev, node_score in nodes:
                # 確認點是不是新加的點以及選取的組合有沒有符合新點的先備條件
                if select & node_bit or select & need_prev != need_prev:
                    continue
                
                new_select = select | node_bit
                new_score = profit + pos * node_score
                if new_score > dp[new_select]:
                    dp[new_select] = new_score
        
        return dp[-1]

# Method 2 - Topological Sort + DFS
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            score.sort()
            return sum(idx * s for idx, s in enumerate(score, 1))
        
        prev = [0] * n
        for u, v in edges:
            prev[v] |= (1 << u)
        
        @cache
        def dfs(node):
            res = 0
            pos = node.bit_count() + 1
            for idx, need_prev in enumerate(prev):
                # 窮舉還沒遇過的節點 idx(==0)而且 idx 的先備條件都達成了
                if (node >> idx & 1) == 0 and (node | need_prev) == node:
                    new_res = dfs(node | 1 << idx) + score[idx] * pos
                    if new_res > res:
                        res = new_res
            return res
        
        return dfs(0)

# Method 3 - Greedy + 剪枝 + Bitmask DP
class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        
        # 依分數由小到大重新編號，方便後續決定節點順序
        reorder = [0] * n
        for j, (_, i) in enumerate(sorted((s, i) for i, s in enumerate(score))):
            reorder[i] = j
        score.sort()

        # 使用 Bitmask 儲存相依集合，鄰接串列儲存直接相連的節點
        above, above_list = [0] * n, [[] for _ in range(n)]
        below, below_list = [0] * n, [[] for _ in range(n)]
        count = [0] * n

        # 根據新編號建立前置、後繼關係，並統計各節點入度
        for a, b in edges:
            a, b = reorder[a], reorder[b]
            above[b] |= 1 << a
            above_list[b].append(a)
            below[a] |= 1 << b
            below_list[a].append(b)
            count[b] += 1

        # 每次移除入度為 0 的節點，建立合法的拓撲排序
        draft_order = []
        while len(draft_order) < n:
            a = next(i for i, c in enumerate(count) if c == 0)
            draft_order.append(a)
            count[a] = -1
            for b in below_list[a]:
                count[b] -= 1

        # 正向傳遞祖先集合，找出每個節點的所有直接與間接祖先
        for a in draft_order:
            for b in below_list[a]:
                above[b] |= above[a]

        # 反向傳遞後代集合，找出每個節點的所有直接與間接後代
        for b in reversed(draft_order):
            for a in above_list[b]:
                below[a] |= below[b]

        # 找出祖先與後代完全相同、可以自由交換位置的節點
        new_edges = []
        for a, b in combinations(range(n), 2):
            if above[a] == above[b] and below[a] == below[b]:
                new_edges.append((a, b))

        # 限制低分節點優先於高分節點，剪除不必要的搜尋分支
        for a, b in new_edges:
            above[b] |= 1 << a

        # 預先整理每個節點的位元、前置條件與分數
        nodes = [(1 << i, prereq, s) for i, prereq, s in zip(range(n), above, score)]

        # 記憶化 DP，紀錄每種剩餘節點集合能取得的最大收益
        @cache
        def dp(mask=2**n - 1):
            res = 0

            # 根據剩餘節點數量，計算下一個節點的排列位置
            mult = n + 1 - mask.bit_count()

            # 嘗試所有尚未選取且前置節點皆已完成的節點
            for bit, prereq, s in nodes:
                if bit & mask and not mask & prereq:

                    # 移除當前節點，累加當前與後續收益並保留最大值
                    res = max(res, dp(mask - bit) + s * mult)

            return res

        # 從所有節點皆未選取的狀態開始搜尋
        return dp()
