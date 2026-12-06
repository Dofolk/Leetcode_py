# ===== Question =====
# 給你一個整數陣列 nums，裡面恰好包含 0 到 n - 1 各一次，目標是把它從小到大排好。
# 每次可以選一個索引 i，花費 cost[i] 將 nums 的前 pre[i] 個元素順序反轉，同一種操作可以重複使用。
# 請回傳完成排序所需的最小總花費，如果無法排好就回傳 -1。

# ===== Thoughts =====
# 這題就是要把 permutation 之後的陣列依照不同長度的前綴反轉後轉成依序的陣列最小花費
# 這邊可以把起始狀態看成是一個端點，現在有 len(pre) 條路可以走
# 每走一條路就會更新端點資訊以及它相對應的花費，這樣的條件下就可以把題目看成是一個 Dijkstra 問題
# 所以這邊就用一個 dict 來記錄目前遇到過的端點組合最小花費多少能抵達，以及一個 heap 來記錄最小花費
# 每次操作的時候就先檢查狀態有沒有遇過、目前狀態不是最終目標
# 最後再確認每條路(pre with cost)的走法抵達的狀態以及目前的 cost 多少，來決定要不要列入候補清單跟更新花費


# Method - Dijkstra's Algorithm
class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        target = tuple(range(len(nums)))
        start = tuple(nums)
        dist = {start: 0}
        hq = [(0, start)]

        while hq:
            dis, node = heappop(hq)
            if dis > dist[node]:
                continue
            if node == target:
                return dis
            for key, weight in zip(pre, cost):
                next_node = node[:key][::-1] + node[key:]
                new_dis = dis + weight
                if new_dis < dist.get(next_node, inf):
                    dist[next_node] = new_dis
                    heappush(hq, (new_dis, next_node))

        return -1

# Method - Bi-directional Dijkstra's Algorithm by GPT
@cache
def prefix_flip(n, k):
    return itemgetter(*range(k - 1, -1, -1), *range(k, n))

class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        n = max(pre)
        if any(nums[i] != i for i in range(n, len(nums))):
            return -1
        start, target = tuple(nums[:n]), tuple(range(n))
        if start == target:
            return 0

        if all(k % 4 < 2 for k in pre):
            inversions = sum(x > y for i, x in enumerate(start) for y in start[i + 1:])
            if inversions % 2:
                return -1

        ops = [(weight, prefix_flip(n, k)) for k, weight in zip(pre, cost) if k > 1]
        same_cost = len({weight for weight, _ in ops}) == 1

        dist = [{start: 0}, {target: 0}]
        layers = {(0, 0): [start], (0, 1): [target]}
        hq = [(0, 0), (0, 1)]
        best = inf

        while hq:
            dis, side = heappop(hq)
            if 2 * dis >= best:
                break

            seen, other = dist[side], dist[1 - side]
            nodes = layers.pop((dis, side))
            if not same_cost:
                nodes = [node for node in nodes if seen[node] == dis]

            for weight, flip in ops:
                new_dis = dis + weight
                if new_dis >= best:
                    continue

                key = (new_dis, side)
                bucket = layers.get(key)
                for next_node in map(flip, nodes):
                    if next_node in seen and seen[next_node] <= new_dis:
                        continue
                    if next_node in other:
                        if same_cost:
                            return new_dis + other[next_node]
                        best = min(best, new_dis + other[next_node])

                    seen[next_node] = new_dis
                    if bucket is None:
                        bucket = layers[key] = []
                        heappush(hq, key)
                    bucket.append(next_node)

        return -1 if best == inf else best
