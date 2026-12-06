# ===== Question =====
# 給你一個二維網格 grid 和目標格 target，每格的數字用 4 個位元表示上、右、下、左哪些方向可以通行。
# 你從網格外出發，可以從任何朝外開放的邊界進入，之後只能沿開放方向走到相鄰格。
# 進入網格算 1 步，之後每移動一格也算 1 步，請回傳到達 target 的最少步數，無法到達就回傳 -1。

# ===== Thoughts =====
# 這題是要找最小步數，所以用 BFS 來找出那一條可以走出去的路徑
# 但因為每個網格點都有限制通道開放的方向所以這邊就需要額外去檢查能不能走
# 思考的方向有兩種，我先站在整個表格的外面，先找看看哪邊能走進去表格內
# 接著再從這些網格點往下做 BFS 探索
# 另一種就是我從 target 往外擴張，BFS 來找看看從 target 有怎樣的路徑走出表格

# Method 1 - BFS (edge to target)
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m, n = len(grid), len(grid[0])
        q = []
        visited = [[False] * n for _ in range(m)]
        
        for idx, row in enumerate(grid):
            for jdx, mask in enumerate(row):
                if (
                    (idx == 0 and mask & 1) or
                    (jdx == n - 1 and mask & 2) or
                    (idx == m - 1 and mask & 4) or 
                    (jdx == 0 and mask & 8)
                ):
                    q.append((idx, jdx))
                    visited[idx][jdx] = True
        
        tx, ty = target
        steps = 1

        while q:
            tmp = q
            q = []
            for row, col in tmp:
                if row == tx and col == ty:
                    return steps
                mask = grid[row][col]
                for idx, (dx, dy) in enumerate(dirs):
                    next_x, next_y = row + dx, col + dy
                    if mask >> idx & 1 and 0 <= next_x < m and 0 <= next_y < n and not visited[next_x][next_y]:
                        q.append((next_x, next_y))
                        visited[next_x][next_y] = True
            steps += 1
        
        return -1

# Method 2 - BFS (target to edge)
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m, n = len(grid), len(grid[0])
        tx, ty = target
        visited = [[False] * n for _ in range(m)]
        visited[tx][ty] = True
        q = [(tx, ty)]
        
        steps = 0
        while q:
            tmp = q
            q = []
            for x, y in tmp:
                mask = grid[x][y]
                for idx, (dx, dy) in enumerate(dirs):
                    if not (mask >> idx & 1):
                        continue
                    next_x, next_y = x + dx, y + dy
                    if not (0 <= next_x < m and 0 <= next_y < n):
                        return steps + 1
                    if not visited[next_x][next_y]:
                        q.append((next_x, next_y))
                        visited[next_x][next_y] = True
            steps += 1
        return -1
