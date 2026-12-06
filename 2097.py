# ===== Question =====
# 給你一組整數配對 pairs，每個配對 [a, b] 的方向固定，代表從 a 走到 b。
# 請重新排列所有配對，讓前一個配對的終點等於下一個配對的起點，例如 [1, 3] 後面可以接 [3, 2]。
# 每個配對都要恰好用一次，題目保證有解，回傳任一個符合條件的排列即可。

# ===== Thoughts =====
# 這題就是去找出題目給定的線段前後順序，然後再把它們串起來
# 所以在找前後順序的時候可以用拓樸排序來操作，因為是有向圖，所以在做圖的時候只記錄單邊
# 紀錄的同時也確認每個 node 的 degree，連接出去就 degree += 1，連接進來就 -= 1
# 這部分要注意，題目說一定有答案所以這樣操作可以保證沒問題，因為那一個答案的起點一定是 degree = 1
# 然後依照 degree 把起始點(degree = 1)找出來，接著透過 dfs 把路徑都補好就可以了

# Method - Topological sort and dfs
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            degree[start] += 1
            degree[end] -= 1
        
        startNode = pairs[0][0]
        for node, val in degree.items():
            if val == 1:
                startNode = node
                break
        
        path = []

        def dfs(current_node):
            while graph[current_node]:
                nextNode = graph[current_node].pop()
                dfs(nextNode)
                path.append((current_node, nextNode))
            return
        
        dfs(startNode)
        return path[::-1]
