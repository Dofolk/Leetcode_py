# ===== Question =====
# 給你一個字串 s，考慮其中所有連續且非空的子字串。
# 每個子字串的分數定義為其中不同字元的數量，例如 "abbca" 的分數為 3。
# 回傳所有子字串的分數總和，即使內容相同，只要位置不同就分別計算。LeetCode

# ===== Thoughts =====
# 這題是要找所有子字串的不同字元數量，所以要找遍所有的話 DP 是個選擇
# 於是去思考說抵達當下位置的時候前面有多少個子字串是現在這個字元去幫忙增加數量的
# 這個做法就是照前一個相同字元的位置，中間這些就是因為這次新增的字元所多出來可以增加的子串
# 接著這些子串要全部蒐集起來，因為這些累積的子串每多一個新字元進來的時候都可以在組成一個新的子串

# 另一種做法是，直接考慮當下位置為第一次出現時能組出多少子串，前面的位置會影響到後面的計算
# 找上一次同字元的位置在哪裡算出左邊的組合可以有幾個，然後是右邊可以隨便選，因為右邊不會改變現在位置為第一次出現的事實
# 這也就是在假設說當下位置是第一次出現的字元，我可以從這個地方做出多少組合出來

# Method 1 - DP
class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        total = 0
        for i, ch in enumerate(s):
            c = ord(ch) - ord("a")
            total += i - last[c]
            ans += total
            last[c] = i
        return ans

# Method 2 - Contribution
class Solution:
    def appealSum(self, s: str) -> int:
        prev, ans = dict(), 0
        tmp = 0
        
        for idx, c in enumerate(s):
            tmp += idx - prev.get(c, -1)
            ans += tmp
            prev[c] = idx
        
        return ans
