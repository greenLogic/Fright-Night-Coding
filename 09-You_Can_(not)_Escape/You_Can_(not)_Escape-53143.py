from collections import deque

# Read and normalize the map
# Each line is stripped of whitespace and converted into a list of characters
# The result is a 2D grid of the mansion layout
with open("09-You_Can_(not)_Escape/hyperskill-dataset-117488379.txt", "r") as file:
    grid = [list(line.strip()) for line in file]


# Implementing the Breadth First Search to roam the shortest path
# Since every movement is equal (no weigths) is a great alternative to Dijkstra
def bfs(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    # The directions' values are mapped
    directions = {
        "U": (-1, 0),
        "D": (1, 0),
        "L": (0, -1),
        "R": (0, 1),
    }

    # A queue is used to create a path to traverse
    # A set is initialized to registered which places have been visited
    queue = deque()
    queue.append((start, ""))
    visited = set()
    visited.add(start)

    # A local starting point and a path to traverse
    while queue:
        (r, c), path = queue.popleft()

        # In case of this coordinate being the goal, return the actual path
        if (r, c) == goal:
            return path

        # The new row and columns are calculated at every step
        # Assuring it is not exiting the grid and
        # Skip movement if the next cell is a wall "#" or has already been visited
        for move, (dr, dc) in directions.items():
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] != "#" and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append(((nr, nc), path + move))

    return None


# Find start and goal positions
start = goal = (0, 0)
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "P":
            start = (i, j)
        elif grid[i][j] == "G":
            goal = (i, j)

# Output the shortest path to the garage
print(bfs(grid, start, goal))
