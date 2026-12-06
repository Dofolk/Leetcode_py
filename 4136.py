# ===== Question =====
# 給你一個整數陣列 nums，目標是讓每一對左右對稱位置的元素都相等。
# 每次操作可以選兩個整數 x 和 y，把陣列中所有值為 x 的元素一次改成 y。
# 請回傳讓陣列變成回文所需的最少操作次數，原本就是回文則回傳 0。

# ===== Thoughts =====
# 回文的特性就是要相對應位置要一樣，所以可以把相對應位置的數字組成一組
# 這些一組的就知道說這些數字都要改成其中的一個同樣數字，可以用 Union find 來做分組別
# 因為題目說數字有可能會到 10 ** 9 這麼大，所以用 dict 來取代 parent 紀錄
# 在做 find 的時候就先檢查端點有沒有存在，沒有的話就先建立之後再做 find
# 接下來操作的時候就看看有沒有在同一組，沒有在同一組的話就把兩個數字給連起來
# 連的時候就要做 ans + 1，因為做"連"的這個動作就是做一次數字的調整操作，所以操作次數就增加一次了


# Method - Union Find
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        parent = dict()
        
        def find(node):
            if node not in parent:
                parent[node] = node
            while parent[node] != node:
                parent[node] = node = parent[parent[node]]
            
            return node
        
        ans = 0
        n = len(nums)
        for idx in range(n // 2):
            parent_x, parent_y = find(nums[idx]), find(nums[n - idx - 1])
            if parent_x != parent_y:
                parent[parent_x] = parent_y
                ans += 1
        
        return ans
