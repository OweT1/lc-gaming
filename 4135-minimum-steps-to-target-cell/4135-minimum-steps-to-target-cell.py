class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        def getDirections(num: int) -> list[tuple[int, int]]:
            directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
            i = 0
            n_directions = []
            while num:
                if num & 1: n_directions.append(directions[i])
                num >>= 1
                i += 1
            return n_directions

        m, n = len(grid), len(grid[0])

        target_directions = getDirections(grid[target[0]][target[1]])
        target_neighbours = [(target[0] + x, target[1] + y) for x, y in target_directions]
        steps = 1
        visited = [[0]*n for _ in range(m)]
        visited[target[0]][target[1]] = 1

        while target_neighbours:
            temp = []
            # Check if direct neighbours are already out of the grid
            for nb_x, nb_y in target_neighbours:
                if nb_x <= -1 or nb_x >= m or nb_y <= -1 or nb_y >= n: return steps
                visited[nb_x][nb_y] = 1
            
            # If no direct neighbours are out of the grid, we will traverse
            for nb_x, nb_y in target_neighbours:
                nb_dirs = getDirections(grid[nb_x][nb_y])
                for dir_x, dir_y in nb_dirs:
                    new_x, new_y = nb_x + dir_x, nb_y + dir_y
                    if new_x <= -1 or new_x >= m or new_y <= -1 or new_y >= n: return steps + 1
                    if not visited[new_x][new_y]: temp.append((new_x, new_y))
                    visited[new_x][new_y] = 1
            target_neighbours = temp.copy()
            steps += 1
        return -1
                
                
        