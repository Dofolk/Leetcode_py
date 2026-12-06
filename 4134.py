# ===== Question =====
# 給你一個整數陣列 nums 和整數 k，每一輪都用該輪開始時的數值來比較相鄰元素。
# 對每個元素，如果它比左鄰大就加 1，如果它小於或等於右鄰就減 1；缺少哪一側就跳過該側，兩個條件都成立時加減會抵消。
# 每輪同時更新所有元素，剛好做完 k 輪後，回傳最後的陣列。

# ===== Thoughts =====
# 這題給定的範圍不大，可以直接暴力法解決
# 然後這一的解法可以做優化，讓整個 process 只要跑 2 * n 就可以了
# 優畫法可以參考靈神的影片https://youtu.be/odPabiZf70I?si=v41n1D1Q-JGamIWK

# Method 1 - Brute Force
class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        ans = list()
        n = len(nums)
        while k > 0:
            ans = nums.copy()
            for idx, val in enumerate(nums):
                if idx > 0 and val > nums[idx - 1]:
                    ans[idx] += 1
                if idx < n - 1 and val <= nums[idx + 1]:
                    ans[idx] -= 1
            nums = ans.copy()
            k -= 1
        return ans

# Method 2 - Optimization
class Solution:
    def process(self, nums, k):
        if k == 0:
            return nums
        ans = nums.copy()
        n = len(nums)
        for idx, val in enumerate(nums):
            if idx > 0 and val > nums[idx - 1]:
                ans[idx] += k
            if idx < n - 1 and val <= nums[idx + 1]:
                ans[idx] -= k

        return ans        

    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        nums = self.process(nums, 1)
        nums = self.process(nums, k - 1)
        return nums
