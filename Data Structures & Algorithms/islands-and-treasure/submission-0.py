#1. dfs or bfs ? 

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        dirs = [(1, 0), (-1, 0), (0, -1), (0, 1)]
        def bfs(row, col):
            q = deque()
            q.append((row, col, 0))
            while q:
                r, c, level = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >=rows or nc < 0 or nc >= cols or grid[nr][nc] == 0 or grid[nr][nc] == -1:
                        continue
                    if grid[nr][nc] > (level + 1):
                        grid[nr][nc] =  level + 1
                        q.append((nr, nc, level + 1))


        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    bfs(row, col)
        
                    