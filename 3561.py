# ===== Question =====
# 給你一個只含小寫英文字母的字串 s。
# 每次刪除最靠左的一對相鄰字元，條件是兩個字母在字母表中相鄰，正反順序都可以，a 和 z 也算相鄰。
# 刪除後將剩餘字元接起來，重複操作直到沒有符合條件的字元對，回傳最後的字串。

# ===== Thoughts =====
# 這題就是去做相鄰配對，因為配對必定連續字串才能相消，所以考慮以 stack 來記錄前面的字元
# 在使用上可以先建立一個相鄰字元的查詢表，然後每次檢查新字源的時候就直接查就可以了
# 查到是相鄰的就直接 stack pop 做相消，沒有的話就把字元丟進去 stack 內

# Method - Stack with mapping dict
mapping = {a: z + b for a, z, b in zip(ascii_lowercase, 'z' + ascii_lowercase, ascii_lowercase[1:] + 'a')}

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for c in s:
            if stack and stack[-1] in mapping[c]:
                stack.pop()
            else:
                stack.append(c)
        
        return ''.join(stack)
