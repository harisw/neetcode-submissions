from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        rows = len(grid)
        for x in range(rows):
            cols = len(grid[x])
            for y in range(cols):
                if grid[x][y] == 1:
                    area = self.getIslandArea(grid, x, y)
                    maxArea = max(area, maxArea)
        return maxArea

    def getIslandArea(self, grid: List[List[int]], x: int, y: int) -> int:
        grid[x][y] = 0
        checkpoints = deque([(x, y)])
        area = 1
        rows = len(grid)
        while checkpoints:
            px, py = checkpoints.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                cx, cy = px + dx, py + dy
                if 0 <= cx < rows and 0 <= cy < len(grid[cx]) and grid[cx][cy] == 1:
                    area += 1
                    grid[cx][cy] = 0
                    checkpoints.append((cx, cy))
        return area