# ===== Question =====
# 給你兩個小寫英文字串 s 和 t，你可以把 s 中最多一個字元換成任意小寫英文字母。
# 目標是讓 s 成為 t 的子序列，也就是能在 t 中從左到右依序找到 s 的所有字元，中間可以跳過字元。
# 如果能做到就回傳 True，否則回傳 False。

# ===== Thoughts =====
# 兩個字串的逐一比對方有有很多可以用，考量到做 subsequence 的操作，DP 可以是第一個想到的做法
# 用 dp 來記錄 t 每個位置之前可以有幾個 s 字元被使用到，這邊就可以拆成兩種來看
# 沒有轉換過(dp[idx][0]) 跟轉換過一次(dp[idx][1])，所以轉換的方式就是 dp[idx + 1][0] = (dp[idx][0] 往後找相同字元的位置)
# dp[idx][1] = min((dp[idx][1] 往後找相同字元的位置), dp[idx][0] + 1)，因為已經把僅有的一個轉換次數用掉，所以會多一個找法
# 這樣遞迴下來，沿著 s 逐個去對應 t 確實可以找到所有的東西，卻也有最佳化的空間，就是 dp 看起來是遞增序列且是狀態紀錄
# 所以可以轉變成最簡單的兩個變數紀錄狀態就可以了 => 第三個寫法，節省空間
# 這邊還可以去考慮說沿著 t 去看看說有賺換跟沒轉換的狀態下對應到的 subsequence 的長度
# 就是說我站在 t 的位置上面去看，我這邊能不能讓子序列長度變長，所以就去判斷字元有沒有符合
# 判斷轉換過跟沒轉換過兩個子序列長度要不要加長，就可以找到答案了
# 這也是 DP 的想法，每次加一個 t 的字元進來，看看能不能把前面說的 dp 的數字加大，直到可以覆蓋整個 s

# Method - Two Pointer with DP Concept
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        # i: tracks the length of the matching subsequence WITHOUT using any replacement
        # j: tracks the length of the matching subsequence WITH at most one replacement used
        # n: the target length of string s we need to match
        i, j, n = 0, 0, len(s)
        
        for ch in t:
            # 1. If the current character in 't' matches the next expected character 
            # for the modified path, advance the 'j' pointer.
            if ch == s[j]:
                j += 1
                
            # 2. If the current character in 't' matches the next expected character
            # for the pure (unmodified) path, advance the 'i' pointer.
            if ch == s[i]:
                i += 1
                # If the pure path somehow overtakes the modified path, 
                # catch up 'j' to 'i' since the pure path is strictly better or equal.
                if j < i:
                    j = i
            
            # 3. If the character didn't match the pure path (ch != s[i]), but the pure 
            # and modified paths were on the same index (i == j), it means we can 
            # spend our single allowed replacement right here to virtually match s[j].
            elif i == j:
                j += 1
                
            # If the modified path (or pure path via catch-up) successfully matched 
            # all characters of 's', we can form the subsequence.
            if j == n:
                return True
                
        return False

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        if n > len(t):
            return False
        no_replace = one_replace = 0
        
        for c in t:
            # 這邊是要盡可能地把紀錄的子序列長度加長，所以取 max 盡力拉長
            one_replace = max(
                no_replace + 1,
                one_replace + 1 if one_replace < n and c == s[one_replace] else one_replace
            )

            if no_replace < n and c == s[no_replace]:
                no_replace += 1
        
        return one_replace >= n

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(t)
        if len(s) > n:
            return False

        no_replace = one_replace = -1

        for ch in s:
            next_one = t.find(ch, one_replace + 1)
            one_replace = min(no_replace + 1, n if next_one == -1 else next_one)

            next_no = t.find(ch, no_replace + 1)
            no_replace = n if next_no == -1 else next_no

            if one_replace >= n:
                return False

        return True
