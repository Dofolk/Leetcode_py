# ===== Question =====
# 給你一個二維矩陣 land，其中 0 代表森林，1 代表農地。
# 所有農地都由完整的矩形區塊組成，不同區塊之間不會上下左右相鄰，但可以對角相鄰。
# 找出每個矩形的左上角與右下角座標，以 [r1, c1, r2, c2] 的格式回傳，順序不限，沒有農地則回傳 []。

# ===== Thoughts =====
# 二維矩陣找座標的問題，第一個想法就是 BFS 或是 DFS，確實是可以做但題目給的條件比較好
# 題目給的農地矩形為避填滿的矩形，中間不會留有任何空地，所以這邊不一定真的需要走遍所有個子過
# 這邊就可以想說我從每個農地的左上角位置，往右能到哪邊以及往下能到哪邊就可以框出整個農地範圍
# 所以這邊就是去考慮哪些地方可以當農地的左上角位置，首先一定要是農地，所以 land 值為 1
# 然後再 row = 0 跟 column = 0 的時候就去注意上面一個 (row) 或是左邊一個 (column) 的值必須為 0
# 因為這樣才能保證現在的位置真的可以當起始點，而不是前一步的後續連貫農地
# 最後就是處理一遍其他的位置，因為其他位置保證 row 跟 column > 1，所以直接判斷目前位置是不是農地
# 以及判斷左邊跟上面兩塊地都是要 = 0，這樣才能符合目前位置是大塊農地的左上角起始點

# Method - 
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ans = []
        m, n = len(land), len(land[0])
        
        def find(row, col):
            # find col end
            col_end = col + 1
            while col_end < n and land[row][col_end]:
                col_end += 1
            # find row end
            row_end = row + 1
            while row_end < m and land[row_end][col]:
                row_end += 1
            return [row, col, row_end - 1, col_end - 1]

        # deal the (0, 0)，就你最特別的存在
        if land[0][0]:
            ans.append(find(0, 0))
        
        # fix row = 0
        for col in range(1, n):
            if land[0][col] and not land[0][col - 1]:
                ans.append(find(0, col))
        
        # fix col = 0
        for row in range(1, m):
            if land[row][0] and not land[row - 1][0]:
                ans.append(find(row, 0))

        for row in range(1, m):
            for col in range(1, n):
                if land[row][col]  == 1 and land[row - 1][col] == 0 and land[row][col - 1] == 0:
                        ans.append(find(row, col))
        
        return ans
