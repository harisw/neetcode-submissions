from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])

        def mark_safe(r: int, c: int) -> None:
            if board[r][c] != 'O':
                return
            board[r][c] = 'S'                      # mark the start cell first
            queue = deque([(r, c)])
            while queue:
                x, y = queue.popleft()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < rows and 0 <= ny < cols and board[nx][ny] == 'O':
                        board[nx][ny] = 'S'          # mark before adding to the queue
                        queue.append((nx, ny))

        # 1. Mark everything reachable from the border as safe
        for r in range(rows):
            mark_safe(r, 0)
            mark_safe(r, cols - 1)
        for c in range(cols):
            mark_safe(0, c)
            mark_safe(rows - 1, c)

        # 2. One pass: remaining O's are surrounded; S's go back to O
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'S':
                    board[r][c] = 'O'