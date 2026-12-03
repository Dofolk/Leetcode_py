# ===== Question =====
# 給你 n 個項目，group[i] 表示項目 i 所屬的群組，-1 表示它不屬於任何群組。
# 你要排列所有項目，讓同一群組的項目連續出現，而且 beforeItems[i] 裡的每個項目都排在 i 前面。
# 回傳任一個符合條件的排列，無解就回傳 []。

# ===== Thoughts =====
# 這題用 graph 跟 in-degree 來模擬拓樸排序每個節點的先後順序該長怎樣
# 先把 graph 跟 in-degree 建立好，然後就可以針對題目要求的 group 跟各自 item 去做前後的比較級
# 然後就先依照 group 排出前後順序，最後再把 group 內各自的 item 順序做好就可以了

# Method - TopologicalSort + Bucket
class Solution:
    def sortItems(self, n, m, group, beforeItems):
        # 重新定義 -1 組別成 m 以上的組別編號
        for idx in range(n):
            if group[idx] == -1:
                group[idx] = m
                m += 1
        
        # graph 紀錄我這個點(或群)之後要有誰，代表有多少人要排在後面
        # indegree 記錄我這個點(或群)有多少單向箭頭指進來，代表有多少人要被排在前面
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]
        item_indegree = [0] * n
        group_indegree = [0] * m

        for curr_item, previous_items in enumerate(beforeItems):
            curr_group = group[curr_item]
            for prev_item in previous_items:
                prev_group = group[prev_item]
                if prev_group == curr_group:
                    item_graph[prev_item].append(curr_item)
                    item_indegree[curr_item] += 1
                else:
                    group_graph[prev_group].append(curr_group)
                    group_indegree[curr_group] += 1
        
        # 算出 group/item 的 graph 跟 indegree 合不合法(有沒有不合法的a>b>c>a)
        # 合法的話 group/item 正確的順序是怎樣把它好好的排序出來
        # queue: list of indegree = 0 的 group/item，代表是可以不用擔心順序問題然後可以直接擺進去排序裡面的東西
        def order(graph, indegree):
            queue = [idx for idx, degree in enumerate(indegree) if degree == 0]
            for node in queue:
                for next_node in graph[node]:
                    indegree[next_node] -= 1
                    if indegree[next_node] == 0:
                        queue.append(next_node)
            return queue if len(queue) == len(graph) else []
        
        correct_group_order = order(group_graph, group_indegree)
        correct_item_order = order(item_graph, item_indegree)
        if not correct_group_order or not correct_item_order:
            return []
        
        # 最後計算每個 group 內的順序
        buckets = [[] for _ in range(m)]
        for item in correct_item_order:
            buckets[group[item]].append(item)
        
        return [item for identifier in correct_group_order for item in buckets[identifier]]
