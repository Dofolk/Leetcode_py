# ===== Question =====
# 給你一個整數陣列 nums，你可以將最多一個元素修改成任意整數。
# 目標是找出最長的連續非遞減子陣列，也就是每個元素都大於或等於前一個元素。
# 回傳修改後能得到的最長非遞減子陣列長度。

# ===== Thoughts =====
# 從左到右掃描，每次遇到下降就更新最長非遞減區間長度
# 判斷能否修改下降處的其中一個元素，合併前後兩段
# 若無法合併則從前一格重新計算，最後比較尾段並回傳最大值
# 每個步驟詳細解釋於下面的註解
# 另一種想法比較簡單，先把每個位置的左右最長的遞增區間長度算出來
# 然後每個位置再去看需不需要使用修改的機會，要改就把左右兩邊給串再一起就好
# 修改的時候只要注意左邊的尾端跟右邊的起頭大小比較就行，確認能不能換當下位置的質就可以了

# Method - 
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        # window_start：可使用修改一次元素的候選區間起點
        # curr_start：當前連續非遞減區間的起點
        best = 2
        window_start = -(nums[0] <= nums[1])
        curr_start = window_start + 1

        # curr_end：當前掃描位置，遇到下降時為區間右開邊界
        for curr_end in range(2, n):
            # 遇到遞增時甚麼都不用更新
            if nums[curr_end - 1] <= nums[curr_end]:
                continue
            
            # 遇到遞減的狀況就先更新一次目前遇到最好的狀況
            best = max(best, curr_end - window_start)
            
            # 若使用修改的機會就能合併現在位置前後兩段，則合併，並更新window_start為curr_start，因為一次機會用掉了
            # 這邊可以想像是把 curr_end 位置附近用一次機會把整個 current non decreasin 的序列給排好，因為用了機會所以更新window_start 到 curr_start
            # 否則從前一格重新計算，意思就是整理不好那就從新來過，前面那一段都不要了
            if (
                nums[curr_end - 2] <= nums[curr_end] or
                (curr_end + 1 < n and nums[curr_end - 1] <= nums[curr_end + 1])
            ):
                window_start = curr_start
            else:
                window_start = curr_end - 1
            # 因為遞減的狀況出現，所以記錄遞增的 curr_start 跟著更新為現在當下的位置，當成是接下來這一段的遞增起頭
            curr_start = curr_end
        
        if window_start < 0:
            return n
        
        return max(best, n - window_start)


# Method 2
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = [1] * n, [1] * n

        for idx in range(1, n):
            if nums[idx] >= nums[idx - 1]:
                left[idx] = left[idx - 1] + 1
        for idx in range(n - 2, -1, -1):
            if nums[idx + 1] >= nums[idx]:
                right[idx] = right[idx + 1] + 1
        
        ans = max(left) + 1
        if ans >= n:
            return n
        
        for idx in range(1, n - 1):
            if nums[idx - 1] <= nums[idx + 1]:
                ans = max(ans, left[idx - 1] + right[idx + 1] + 1)
        
        return ans
