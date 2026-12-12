# ===== Question =====
# 給你一個整數陣列 nums，必須將恰好一個元素替換成 [-10⁵, 10⁵] 範圍內的任意整數。
# 替換後，從陣列中選取三個不同索引的元素相乘。
# 回傳所有可能的替換及選取方式中，能得到的最大乘積。

# ===== Thoughts =====
# 三個數字的相乘，其中有一個數字可以自己控制，所以代表要從給定的 nums 取出兩個
# 因為可以自己控制，所以取出來的兩個數字選擇最大的絕對值就可以了
# 如果是負的，自己控制的數字就用負數，正數的話就直接用正數就好
# 所以這邊要做出最大的絕對值就是可以用兩個最小值、一個最大值一個最小值跟兩個最大值做相乘
# 這邊會有這麼多選項就是因為題目給的數字有機會出現負數，所以要注意最小值那邊的相乘數字
# 可以用 sorting 來取得，也可以單次循歷來取得需要的數字

# Method - Two Pointer with DP Concept
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        min1, min2, max1, max2 = inf, inf, -inf, -inf
        for num in nums:
            if num <= min1:
                min1, min2 = num, min1
            elif num < min2:
                min2 = num
            if num >= max1:
                max1, max2 = num, max1
            elif num > max2:
                max2 = num
        
        return max(
            abs(min1 * min2),
            abs(min1 * max1),
            abs(max1 * max2)
        ) * 10 ** 5
