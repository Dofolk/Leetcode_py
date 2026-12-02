# ===== Question =====
# 給你一個字串 s 和一組索引配對 pairs，每次可以選一對索引，交換這兩個位置的字元。
# 每一對都可以重複使用，因此能透過配對串連起來的位置，裡面的字元可以任意重排。
# 回傳經過零次或多次交換後，能得到的字典序最小字串。

# ===== Thoughts =====
# 這題就是經典的 Union Find 的題目，先把每個可交換的位置各自組好
# 接著把各自組別所含的字元做好排序(這邊用 heap)
# 最後重建整個字串出來，每個位置就找他的組別，找到組別之後就把自緣 heappop 出來填上即可

# Method - Union Find
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parents = list(range(n))
        size = [1] * n
        
        def find(node):
            while parents[node] != node:
                parents[node] = node = parents[parents[node]]
            return node
        
        for u, v in pairs:
            u_parent, v_parent = find(u), find(v)
            if u_parent == v_parent:
                continue
            if size[u_parent] < size[v_parent]:
                u_parent, v_parent = v_parent, u_parent
            parents[v_parent] = u_parent
            size[u_parent] += size[v_parent]
        
        union_s = defaultdict(list)
        for idx, c in enumerate(s):
            heappush(union_s[find(idx)], c)
        
        ans = ""
        for idx in range(n):
            ans += heappop(union_s[find(idx)])
        
        return ans
