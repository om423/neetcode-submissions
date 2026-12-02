class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        visited = set()
        def bfs(r, c):
            count = 0
            visited.add((r, c))
            queue = deque()
            queue.append((r, c))

            while queue:
                row, col = queue.popleft()
                count += 1

                for dr, dc in directions:
                    nr, nc = row + dr, col + dc

                    if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in visited):
                        queue.append((nr, nc))
                        visited.add((nr, nc))
            return count
            
        largest = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    count = bfs(r, c)
                    largest = max(count, largest)

        return largest

