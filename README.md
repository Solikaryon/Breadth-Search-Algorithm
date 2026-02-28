# Breadth Search Algorithm (BFS) - Pathfinding Visualizer

A Python implementation of the Breadth-First Search (BFS) algorithm with interactive Pygame visualization for pathfinding on a 2D grid map.

## Description

This project implements a **Breadth-First Search (BFS)** algorithm to find the shortest path between two points on a 2D grid map. The algorithm supports 8-directional movement and includes a visual representation using Pygame, allowing users to interactively visualize the pathfinding process.

## Features

- **BFS Algorithm Implementation** - Finds the shortest path between two points
- **8-Directional Movement** - Support for diagonal and cardinal directions
- **Interactive Pygame Visualization** - Visual representation of the map, obstacles, start/goal, and found path
- **Numpy-Based Map Loading** - Supports .npy format for map data
- **Click-to-Search Button** - Interactive UI for triggering pathfinding
- **Path Reconstruction** - Automatically traces back the path from goal to start
- **Visited Map Tracking** - Displays which cells were explored during the search

## Requirements

- Python 3.6 or higher
- Pygame
- NumPy

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install pygame numpy
```

## Usage

### Running the Application

```bash
python "Breadth Search Algorithm.py"
```

### Interactive Features

1. **Map Display**
   - **White cells** - Walkable terrain
   - **Black cells** - Obstacles/walls
   - **Green cell** - Start position
   - **Red cell** - Goal/destination
   - **Blue cells** - Path found by algorithm

2. **Search Button**
   - Click the "Search" button in the top-left corner
   - The algorithm will compute the shortest path
   - The path will be highlighted in blue on the map

### Default Configuration

```python
# Map dimensions
Map loaded from: mapaProfundidad2.npy

# Start and goal positions
start = [6, 8]      # Column 6, Row 8
goal = [38, 42]     # Column 38, Row 42

# Tile size (visual scaling)
tile_size = 10 pixels
```

## Code Structure

### MapaNode Class

Represents a single node in the search space:

```python
class MapaNode:
    def __init__(self, position, parent=None):
        self.parent = parent        # Reference to parent node
        self.position = position    # [row, col] coordinates
    
    def __eq__(self, other):
        # Compare positions for equality
```

**Attributes:**
- `position` - [row, column] coordinates in the grid
- `parent` - Reference to the previous node (for path reconstruction)

### breadthSearch Class

Main pathfinding algorithm implementation:

```python
class breadthSearch:
    def run(self, mapa, start, end):
        # Returns: (path, visited_map)
```

**Parameters:**
- `mapa` - 2D numpy array (1 = walkable, 0 = obstacle)
- `start` - [x, y] coordinates of start position
- `end` - [x, y] coordinates of goal position

**Returns:**
- `path` - List of [row, col] coordinates forming the shortest path
- `visited` - 2D numpy array showing explored cells (1 = visited)

### Movement Directions

The algorithm supports 8 directions with costs:

```python
movements = [
    [-1, -1, 1.4],  # Top-left (diagonal)
    [0, -1, 1],     # Left
    [1, -1, 1.4],   # Bottom-left (diagonal)
    [-1, 0, 1],     # Top
    [1, 0, 1],      # Bottom
    [-1, 1, 1.4],   # Top-right (diagonal)
    [0, 1, 1],      # Right
    [1, 1, 1.4]     # Bottom-right (diagonal)
]
```

**Cost values:**
- Cardinal directions (up, down, left, right): cost = 1
- Diagonal directions: cost = 1.4 (√2)

## Algorithm Explanation

### Breadth-First Search (BFS)

1. **Initialize** the queue with the start node
2. **Loop** while queue is not empty:
   - Dequeue the first node
   - If it's the goal node, stop
   - Explore all valid adjacent nodes (8 directions)
   - Skip if: out of bounds, already visited, or obstacle
   - Add valid nodes to queue and mark as visited
3. **Reconstruct path** by following parent references back to start
4. **Return** path and visited map

### Time Complexity

- **Worst case:** O(V + E) where V = vertices (cells), E = edges (movements)
- **Space complexity:** O(V) for queue and visited array

### Why BFS?

BFS guarantees the shortest path in unweighted graphs. It explores nodes level by level, ensuring that the first path found to the goal is the shortest.

## Map Format

The map is loaded from a NumPy binary file (.npy):

```python
mapaAlg = np.load('mapaProfundidad2.npy')
```

**Map Requirements:**
- 2D NumPy array
- Values: 1 (walkable) or 0 (obstacle)
- Format: .npy (NumPy binary format)

### Creating a Custom Map

```python
import numpy as np

# Create a 50x50 grid (all walkable)
custom_map = np.ones((50, 50))

# Add some obstacles (0 = obstacle)
custom_map[10:20, 15:25] = 0

# Save the map
np.save('custom_map.npy', custom_map)
```

## Customization Guide

### Changing Start and Goal Positions

```python
start = [6, 8]      # [row, col]
goal = [38, 42]     # [row, col]
```

### Changing Tile Size

```python
tile_size = 15  # Pixels per cell (default: 10)
```

### Changing Colors

```python
BLACK = pg.Color('black')      # Obstacles
WHITE = pg.Color('white')      # Walkable
GREEN = pg.Color('green')      # Start
RED = pg.Color('red')          # Goal
BLUE = pg.Color('blue')        # Path
```

### Modifying Movement Directions

To use only 4-directional movement (no diagonals):

```python
movements = [
    [0, -1, 1],      # Left
    [1, 0, 1],       # Bottom
    [-1, 0, 1],      # Top
    [0, 1, 1]        # Right
]
```

### Changing Map File

```python
mapaAlg = np.load('your_custom_map.npy')
```

## Advanced Usage

### Analyzing Visited Cells

After running the search, examine which cells were explored:

```python
camino, mapavisited = search.run(mapaAlg, start, goal)

# Count visited cells
visited_count = np.sum(mapavisited)
print(f"Cells explored: {visited_count}")

# Efficiency ratio
efficiency = len(camino) / visited_count
print(f"Path efficiency: {efficiency:.2%}")
```

### Visualizing Visited Cells

```python
# Draw visited cells in a different color
for y in range(height):
    for x in range(width):
        if mapavisited[y, x] == 1 and [x, y] not in [(p[1], p[0]) for p in camino]:
            rect = pg.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
            pg.draw.rect(background, YELLOW, rect)  # Yellow for visited
```

### Performance Optimization

For large maps, reduce FPS update rate:

```python
clock.tick(60)  # Increase from default 30 FPS
```

## Pygame Interface Details

### Button Interaction

The search button is located at coordinates:
- X: 10-150 pixels
- Y: 10-40 pixels

**Visual feedback:**
- Hover: Light gray background
- Normal: Dark gray background

### Display Layout

```
[Search Button Area] <- 50px height
[Map Area]          <- height * tile_size
[Total width]       <- width * tile_size
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "FileNotFoundError: mapaProfundidad2.npy" | Ensure the .npy file is in the same directory as the script |
| "No module named 'pygame'" | Run `pip install pygame` |
| "No module named 'numpy'" | Run `pip install numpy` |
| Path not shown on map | Click the "Search" button to trigger the algorithm |
| Window closes immediately | Ensure all files are in the correct directory |
| Slow performance on large maps | Increase tile_size or reduce FPS (clock.tick value) |

## Performance Considerations

1. **Map Size Impact** - Larger maps require more memory and computation
2. **Tile Size** - Smaller tiles (< 5px) may impact visual performance
3. **FPS Setting** - Default 30 FPS is suitable for most systems
4. **Algorithm Efficiency** - BFS is optimal for unweighted grids

## Dependencies Overview

| Library | Purpose |
|---------|---------|
| Pygame | GUI and visualization |
| NumPy | Map data handling and array operations |
| Python stdlib | Standard functions and data structures |

## Future Enhancements

Possible improvements to the implementation:

1. **Alternative Algorithms** - Add A*, Dijkstra's, or Depth-First Search
2. **Weighted Graphs** - Support variable terrain costs
3. **Real-time Search** - Continuous pathfinding as positions change
4. **Multiple Obstacles** - Dynamic obstacle placement
5. **Multiple Paths** - Find k-shortest paths
6. **Performance Metrics** - Display algorithm statistics (nodes explored, path length, time)
7. **Save/Load Maps** - GUI for creating and modifying maps
8. **Network Compatibility** - Server-client pathfinding architecture

## Algorithm Comparison

| Algorithm | Time Complexity | Space | Optimal | Use Case |
|-----------|-----------------|-------|---------|----------|
| BFS | O(V+E) | O(V) | ✓ | Unweighted graphs |
| DFS | O(V+E) | O(h) | ✗ | Memory-limited |
| Dijkstra | O((V+E)log V) | O(V) | ✓ | Weighted graphs |
| A* | O((V+E)log V) | O(V) | ✓ | Heuristic-guided |

## Technical Specifications

- **Coordinates System** - Row-major (row, column) format with origin at top-left
- **Queue Management** - Manual index tracking (tusiguele variable) instead of collections.deque
- **Visited Tracking** - 2D NumPy array for O(1) lookup
- **Path Reconstruction** - Parent reference chain traversal

## Author

**Monjaraz Briseno Luis Fernando**

Created: March 26, 2023

## License

This project is provided as-is for educational purposes.

## References

- Breadth-First Search Wikipedia: https://en.wikipedia.org/wiki/Breadth-first_search
- Pygame Documentation: https://www.pygame.org/docs/
- NumPy Documentation: https://numpy.org/doc/

---

For questions, issues, or contributions, please contact the author.
