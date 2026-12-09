# ===== Question =====
# 給你兩個字串 s、sub 和替換規則 mappings，其中 [a, b] 表示可以把 sub 裡的 a 改成 b。
# sub 的每個位置都可以保留原字元，或依規則替換一次，例如有 e → 3 時，leet 可以只改第一個 e，變成 l3et。
# 如果能讓 sub 完全符合 s 中某一段連續子字串，就回傳 True，否則回傳 False。

# ===== Thoughts =====
# 這題因為給的大小有限制住，所以其實可以暴力解。
# 這題也有更好的算法來做就是用 bit mask 來處理，概念就是對於 s 每個位置去評估他能不能當 sub 的起點
# 用 bit manipulation 做到快速的比對跟評斷，流程直接參考底下註解跟 appendix

# Method - Brute Force
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        trans_map = defaultdict(set)
        for old, new in mappings:
            trans_map[old].add(new)
        
        n, m = len(s), len(sub)
        
        for idx in range(n - m + 1):
            jdx = 0
            while jdx < m and (s[idx + jdx] == sub[jdx] or s[idx + jdx] in trans_map[sub[jdx]]):
                jdx += 1
            if jdx == m:
                return True
        
        return False

# Method 2 - Bit Mask
# 用 bit mask 的方法來記錄每個 s 的字元出現的位置以及篩選 sub 的字元可以出現的位置
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # 紀錄 s 裡面每個字元的位置
        pos = dict()
        for idx, c in enumerate(s):
            pos[c] = pos.get(c, 0) | (1 << idx)
        # 紀錄可轉換的字元有哪些以及對應關係
        trans = dict()
        for old, new in mappings:
            trans.setdefault(old, set()).add(new)
        # res: 紀錄每個位置當起點的可行性，1 代表可行，0則不行
        # seen: 紀錄有看過的字元結合可轉換字元之後的 position mask，代表說對於給定的字元 c 本身及轉換後可以出現在 s 的哪裡
        res = (1 << len(s)) - 1
        seen = dict()
        for idx, c in enumerate(sub):
            if c not in seen:
                pos_mask = pos.get(c, 0)
                for new_char in trans.get(c, ()):
                    pos_mask |= pos.get(new_char, 0)
                seen[c] = pos_mask
            # 這邊比對 sub 第 idx 個字元 c，因為是 sub 的第 idx 個字元，它最早出現的位置是在 s (pos_mask) 的第 idx 個字元，所以這邊就把 pos_mask 做個 shift
            res &= seen[c] >> idx
            # 當所有位置都不可能成為起點時就直接回傳 False
            if not res:
                return False
        
        return True

# Appendix - bit manipulation process
# 
# Example：s = "lekefool3e7bar"； sub = "leet"； mappings = [["e", "3"], ["t", "7"], ["t", "8"]]
#   11111111111111   初始 res
# & 00000010000001   idx = 0，00000010000001 >> 0
#         ↓
#   00000010000001   res
# & 00000110000101   idx = 1，00001100001010 >> 1，這邊最右邊的 1 就是 sub 的 le 的 e 有對上並歸屬在 idx 0 起頭的那一段，中間的 1 也是同道理
#         ↓
#   00000010000001   res
# & 00000011000010   idx = 2，00001100001010 >> 2
#         ↓
#   00000010000000   res
# & 00000010000000   idx = 3，00010000000000 >> 3
#         ↓
#   00000010000000   最終 res
