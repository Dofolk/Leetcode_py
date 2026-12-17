# ===== Question =====
# 給你一個整數陣列 nums，可以將最多一個元素修改成任意整數。
# 目標是找出最長的連續等差子陣列，也就是所有相鄰元素的差值都相同。
# 回傳修改後能得到的最長等差子陣列長度。

# ===== Thoughts =====
# 從左到右掃描，每次遇到不同公差就更新最長區間長度
# 主要判斷目前記錄的左邊公差以及右邊功能有沒有辦法對上，跟只有左邊公差的狀況能不能左邊的區間
# 每個步驟詳細解釋於下面的註解，可以輔以 difference list 會比較好懂
# 另一種想法比較簡單，先把每個位置的左右最長的等差區間長度算出來
# 然後每個位置再去看需不需要使用修改的機會，要改就把左右兩邊給串再一起就好
# 修改的時候只要確認目前位置把公差差距抹平之後能不能對上就好

# Method - 
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        best = 3
        
        # prev_start: 前一段等差數列的起點
        # curr_start: 目前這段等差數列的起點
        # window_start: 可以修改一次的等差數列的起點
        # brdige_start: 修改中間元素之後，可以用來銜接前後數列的起點
        prev_start = curr_start = window_start = bridge_start = 0
        diff = nums[1] - nums[0]

        for idx in range(2, n):
            # 確認新的公差
            new_diff = nums[idx] - nums[idx - 1]
            if new_diff == diff:
                continue
            
            # 比較誰比較大: 修改一次的區間起點到目前位置 vs 修改當前元素的區間長度
            best = max(best, idx - window_start, idx - curr_start + 1)
            
            # 修改 idx - 2，看能不能把左邊的數列接上新公差
            # 以 difference list 來看(ex:1115(-3)111 -> 11111111)就是把左右邊中間的差距試試看能不能磨平並將兩邊連接上
            window_start = idx - 2
            if idx >= 3 and nums[idx - 1] - nums[idx - 3] == 2 * new_diff:
                window_start = bridge_start
            
            # 修改 idx - 1，然後紀錄下一次銜接的起點
            # 以 difference list 來看(ex:1115(-3) -> 11111)就是因為不知道右邊的公差，先試著把左邊的公差做延伸
            bridge_start = idx - 2
            if idx >= 3 and nums[idx] - nums[idx - 2] == 2 * (nums[idx - 2] - nums[idx - 3]):
                bridge_start = prev_start
                best = max(best, idx - bridge_start + 1)
            
            prev_start, curr_start = curr_start, idx - 1
            diff = new_diff
        
        return min(n, max(best, n - window_start, n - curr_start + 1))

# Method 2
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        diff = [inf]
        for idx in range(len(nums) - 1):
            diff.append(nums[idx] - nums[idx + 1])
        diff.append(inf)
        n = len(diff)

        left, right = [1] * n, [1] * n
        for idx in range(1, n):
            if diff[idx] == diff[idx - 1]:
                left[idx] = left[idx - 1] + 1
        for idx in range(n - 2, -1, -1):
            if diff[idx + 1] == diff[idx]:
                right[idx] = right[idx + 1] + 1
        
        ans = max(left) + 1

        for idx in range(1, n - 2):
            curr_sum = diff[idx] + diff[idx + 1]
            L = left[idx - 1] if curr_sum == (diff[idx - 1] * 2) else 0
            R = right[idx + 2] if curr_sum == (diff[idx + 2] * 2) else 0
            ans = max(ans, L + 2 + R)
        
        return min(ans, len(nums) - 1) + 1
