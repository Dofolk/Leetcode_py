# ===== Question =====
# 給你一個整數陣列 nums，考慮其中所有連續且非空的子陣列。
# 每個子陣列的範圍值（Range）定義為該子陣列的最大值減去最小值。
# 回傳所有子陣列的範圍值總和。

# ===== Thoughts =====
# 題目可以直接暴力解，用 rolling max 跟 min 來把每個區間段的 range 求出來總合起來
# 這題還可以針對時間運算做最佳化，考慮到 range 的 monotonic 性質以及用 count 累加來計算累積子陣列的概念
# 將所有子陣列依照結尾位置分組，利用 curr_subs 紀錄當前位置結尾的所有子陣列 Range 總和
# 當加入新元素時，原有子陣列的最大值只可能增加、最小值只可能減少，因此 Range 只會增加或維持不變
# 利用兩個單調堆疊 high、low，分別紀錄各子陣列的最大值、最小值，並合併具有相同極值的子陣列數量 c
# 當新元素改變原有極值時，將極值的變化量乘上受影響的子陣列數量 c，累加至 curr_subs 即可完成更新
# 由於新增的單元素子陣列 Range 為零，因此只需將每輪更新後的 curr_subs 累加至 ans，即可在 O(n) 時間內得到答案

# Method 1 - Brute force (rolling max and min)
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        
        for idx, num in enumerate(nums):
            mx = mn = num
            for jdx in range(idx - 1, -1, -1):
                if nums[jdx] > mx:
                    mx = nums[jdx]
                if nums[jdx] < mn:
                    mn = nums[jdx]
                
                ans += mx - mn
        
        return ans

# Method 2 - 
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = curr_subs = 0
        high, low = [], []

        for num in nums:
            count = 1
            while high and high[-1][0] <= num:
                val, c = high.pop()
                curr_subs += (num - val) * c
                count += c
            high.append((num, count))

            count = 1
            while low and low[-1][0] >= num:
                val, c = low.pop()
                curr_subs += (val - num) * c
                count += c
            low.append((num, count))

            ans += curr_subs
        
        return ans
