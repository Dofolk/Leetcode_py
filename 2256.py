# ===== Question =====
# 對陣列 nums 的每個索引 i，在 nums[i] 後面切一刀，左段包含 nums[i]，右段從下一個元素開始。
# 分別將兩段的平均值向下取整，再計算兩者差的絕對值；右段為空時，平均值算 0。
# 回傳讓這個差值最小的索引 i，若有多個索引並列，就回傳最小的那個。

# ===== Thoughts =====
# 這題可以直接做就好了，因為會去計算總和跟區段總和，但又不需要去更新數字
# 所以選擇直接使用 prefix 即可，先算總 total 是多少，然後再逐個位置去找差距就可以了

# Method - 
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        m = 10 ** 5 + 1
        n = len(nums)
        if n == 1:
            return 0
        ans = 0
        prefix = 0

        for idx, num in enumerate(nums):
            prefix += num
            right_d = n - idx - 1
            right = (total - prefix) // right_d if right_d else 0
            diff = abs(prefix // (idx + 1) - right)
            if diff < m:
                m = diff
                ans = idx
        
        return ans
