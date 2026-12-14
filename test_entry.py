#!/usr/bin/env python3
"""Test suite for maze solver."""

import unittest
import random
from collections import deque
from main import solve_maze


def brute_bfs(grid, R, C, start, end):
    """Reference BFS implementation for validation."""
    if start == end:
        return 0
    
    queue = deque([(start, 0)])
    visited = {start}
    
    while queue:
        (r, c), dist = queue.popleft()
        
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in visited:
                if grid[nr][nc] != '#':
                    if (nr, nc) == end:
                        return dist + 1
                    visited.add((nr, nc))
                    queue.append(((nr, nc), dist + 1))
    
    return -1


class TestMazeSolver(unittest.TestCase):
    
    def test_sample_case_1(self):
        """Test first sample case."""
        grid = [
            "S.#..",
            "..#..",
            ".#..E",
            "....."
        ]
        result = solve_maze(grid, 4, 5, (0, 0), (2, 4))
        self.assertEqual(result, 8)
    
    def test_sample_case_2(self):
        """Test second sample case (unreachable)."""
        grid = [
            "S#E",
            "###",
            "..."
        ]
        result = solve_maze(grid, 3, 3, (0, 0), (0, 2))
        self.assertEqual(result, -1)
    
    def test_adjacent(self):
        """Test adjacent start and end."""
        grid = ["SE"]
        result = solve_maze(grid, 1, 2, (0, 0), (0, 1))
        self.assertEqual(result, 1)
    
    def test_same_position(self):
        """Test start equals end."""
        grid = ["S"]
        result = solve_maze(grid, 1, 1, (0, 0), (0, 0))
        self.assertEqual(result, 0)
    
    def test_corridor_horizontal(self):
        """Test long horizontal corridor."""
        grid = ["S" + "." * 118 + "E"]
        result = solve_maze(grid, 1, 120, (0, 0), (0, 119))
        self.assertEqual(result, 119)
    
    def test_corridor_vertical(self):
        """Test long vertical corridor."""
        grid = ["S"] + ["."] * 118 + ["E"]
        result = solve_maze(grid, 120, 1, (0, 0), (119, 0))
        self.assertEqual(result, 119)
    
    def test_boxed_start(self):
        """Test completely boxed start."""
        grid = [
            "###",
            "#S#",
            "###",
            ".E."
        ]
        result = solve_maze(grid, 4, 3, (1, 1), (3, 1))
        self.assertEqual(result, -1)
    
    def test_minimal_2x2(self):
        """Test minimal 2x2 maze."""
        grid = [
            "S.",
            ".E"
        ]
        result = solve_maze(grid, 2, 2, (0, 0), (1, 1))
        self.assertEqual(result, 2)
    
    def test_random_small_mazes(self):
        """Test random small mazes against brute force."""
        random.seed(42)
        for _ in range(50):
            R = random.randint(2, 10)
            C = random.randint(2, 10)
            
            # Generate random maze
            grid = []
            for r in range(R):
                row = ''.join(['#' if random.random() < 0.3 else '.' for _ in range(C)])
                grid.append(row)
            
            # Place S and E
            sr, sc = random.randint(0, R-1), random.randint(0, C-1)
            er, ec = random.randint(0, R-1), random.randint(0, C-1)
            
            grid[sr] = grid[sr][:sc] + 'S' + grid[sr][sc+1:]
            grid[er] = grid[er][:ec] + 'E' + grid[er][ec+1:]
            
            result = solve_maze(grid, R, C, (sr, sc), (er, ec))
            expected = brute_bfs(grid, R, C, (sr, sc), (er, ec))
            
            self.assertEqual(result, expected, 
                f"Failed on maze:\n" + '\n'.join(grid))
    
    def test_serpentine_corridor(self):
        """Test serpentine maze pattern."""
        # Create a serpentine path
        grid = []
        grid.append("S" + "." * 9)
        grid.append("#########.")
        grid.append("." * 9 + ".")
        grid.append("." + "#########")
        grid.append("." * 9 + "E")
        
        # Path length should be: 9 + 1 + 9 + 1 + 9 = 29
        result = solve_maze(grid, 5, 10, (0, 0), (4, 9))
        expected = brute_bfs(grid, 5, 10, (0, 0), (4, 9))
        self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main()
