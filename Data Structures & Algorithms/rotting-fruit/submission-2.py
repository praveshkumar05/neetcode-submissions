class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows, cols = len(grid), len(grid[0]) 
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        def bfs(row, col)->int:
            dq = deque()
            dq.append((row, col, 0))
            level = 0
            while dq:
                r, c, time = dq.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols or grid[nr][nc] != 1:
                        continue
                    grid[nr][nc] = 0
                    level = max(level, time + 1)
                    dq.append((nr, nc, time + 1))
                
            return level

        maximumTime = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 2:
                    maximumTime = max(maximumTime, bfs(row, col))
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    return -1;
        return maximumTime
                    
        