from collections import deque

class Solution:
    rows = 0
    cols = 0
    def solve(self, board: List[List[str]]) -> None:
        self.rows, self.cols = len(board), len(board[0])
        visited = set()

        for x in range(self.rows):
            for y in range(self.cols):
                if self.getKey(x,y) in visited or board[x][y] != 'O':
                    continue
                
                visited.add(self.getKey(x,y))
                self.captureRegion(board, x, y, visited)
        return None


    def captureRegion(self, board: List[List[str]], x: int, y: int, visited: set) -> None:
        toCapture, shouldCapture = [], True
        toExplore = deque([(x, y)])
        
        while toExplore:
            px, py = toExplore.popleft()
            toCapture.append((px, py))
            if px in (0, self.rows - 1) or py in (0, self.cols - 1):
                shouldCapture = False

            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                cx, cy = px + dx, py + dy

                if 0 <= cx < self.rows and 0 <= cy < self.cols \
                 and board[cx][cy] == 'O' and self.getKey(cx, cy) not in visited:
                    visited.add(self.getKey(cx, cy))
                    toExplore.append((cx, cy))

        if not shouldCapture:
            return
        
        for px, py in toCapture:
            board[px][py] = 'X'
        return


    def getKey(self, x: int, y: int) -> tuple:
        return (x, y)