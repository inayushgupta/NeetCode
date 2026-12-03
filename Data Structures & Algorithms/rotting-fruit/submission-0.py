class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        m, n = len(grid), len(grid[0])
        queue = collections.deque()
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        time = 0
        fresh = 0 

        for row in range(m):
            for col in range(n):

                if grid[row][col] == 2:
                    queue.append((row, col))
                elif grid[row][col] == 1:
                    fresh += 1
                
        while queue and fresh > 0:
            time += 1
            l = len(queue)

            for _ in range(l):

                r, c = queue.popleft()

                for rx, cx in directions:
                    nr, nc = r+rx, c+cx

                    # conditions
                    if (0 <= nr < m and 0 <= nc < n) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))

        return time if fresh == 0 else -1

