from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        island = 0
        rows, cols = len(grid), len(grid[0])
        for x in range(rows):
            for y in range(cols):
                if grid[x][y] == '1':
                    island += 1
                    self.markIsland(grid, x, y)
        return island

    def markIsland(self, grid: List[List[str]], x: int, y: int) -> None:
        checkpoints = deque([])
        grid[x][y] = '0'
        checkpoints.append((x, y))
        rows, cols = len(grid), len(grid[0])
        while checkpoints:
            px, py = checkpoints.popleft()
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                cx, cy = px + dx, py + dy
                if 0 <= cx < rows and 0 <= cy < cols and grid[cx][cy] == '1':
                    grid[cx][cy] = '0'
                    checkpoints.append((cx, cy))