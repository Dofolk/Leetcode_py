# ===== Question =====
# 給你一個元素互不重複的整數陣列 nums，以及一串要依序執行的操作 operations。
# 每個操作 [a, b] 都把 nums 裡值為 a 的元素原地改成 b，題目保證執行當下 a 一定存在，且 b 尚未出現於當前陣列中。
# 回傳所有操作完成後的 nums。

# ===== Thoughts =====
# 題目給的條件非常好，保證存在與不存在，所以這題可以直接做模擬就好
# 做模擬的時候可以先用字典來記錄每個需要交換的數字追根溯源回去對應到的是誰
# 然後再跑遍 nums，把對應的數字填上就好了
# 3 -> 4 -> 34 -> 10，這邊 mapping 就會記錄 3 -> 10，你逆推回去的

# Method - Simulation
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mapping = dict()
        for old, new in reversed(operations):
            mapping[old] = mapping.get(new, new)
        return [mapping.get(num, num) for num in nums]

# Method - Simulation
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        val_to_idx = dict()
        for idx, val in enumerate(nums):
            val_to_idx[val] = idx
        
        for old, new in operations:
            idx = val_to_idx[old]
            val_to_idx[new] = idx
            nums[idx] = new
        
        return nums
