
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        rows, cols = len(grid), len(grid[0])
        dq = deque()
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 2:
                    dq.append((row, col))

        dirs = [(1, 0), (-1 , 0), (0, 1), (0, -1)]
        level = -1
        while dq:
            size = len(dq)
            level += 1
            while size:
                r, c= dq.popleft()
                size-=1
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if  nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                        continue
                    if grid[nr][nc] == 0 or grid[nr][nc] == 2:
                        continue
                    grid[nr][nc] = 2
                    dq.append((nr, nc))
        
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    return -1
        
        return max(0, level)

                
            
            



        
        