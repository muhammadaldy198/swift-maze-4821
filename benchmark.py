#!/usr/bin/env python3
"""Benchmark maze solver performance."""

import time
import random
from collections import deque
from main import solve_maze


def generate_random_maze(R, C, wall_prob=0.3):
    """Generate a random maze with given dimensions."""
    grid = []
    for r in range(R):
        row = ''.join(['#' if random.random() < wall_prob else '.' for _ in range(C)])
        grid.append(row)
    
    # Ensure start and end are passable
    sr, sc = random.randint(0, R-1), random.randint(0, C-1)
    er, ec = random.randint(0, R-1), random.randint(0, C-1)
    
    grid[sr] = grid[sr][:sc] + 'S' + grid[sr][sc+1:]
    grid[er] = grid[er][:ec] + 'E' + grid[er][ec+1:]
    
    return grid, (sr, sc), (er, ec)


def generate_open_maze(R, C):
    """Generate an open maze (no walls)."""
    grid = ['.' * C for _ in range(R)]
    grid[0] = 'S' + grid[0][1:]
    grid[R-1] = grid[R-1][:C-1] + 'E'
    return grid, (0, 0), (R-1, C-1)


def generate_serpentine(R, C):
    """Generate a serpentine corridor maze."""
    grid = []
    for r in range(R):
        if r % 2 == 0:
            if r == 0:
                row = 'S' + '.' * (C-1)
            else:
                row = '.' * (C-1) + '.'
        else:
            row = '#' * (C-1) + '.'
        grid.append(row)
    
    if R > 1:
        grid[-1] = '.' * (C-1) + 'E'
    
    return grid, (0, 0), (R-1, C-1)


def baseline_bfs(grid, R, C, start, end):
    """Baseline single-direction BFS with deque."""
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


def benchmark_scenario(name, test_cases):
    """Benchmark a scenario with multiple test cases."""
    total_cells = sum(len(grid) * len(grid[0]) for grid, _, _ in test_cases)
    
    # Warm up
    for grid, start, end in test_cases[:min(5, len(test_cases))]:
        solve_maze(grid, len(grid), len(grid[0]), start, end)
    
    # Benchmark optimized solver
    start_time = time.perf_counter()
    for grid, start, end in test_cases:
        solve_maze(grid, len(grid), len(grid[0]), start, end)
    opt_time = time.perf_counter() - start_time
    
    # Benchmark baseline
    start_time = time.perf_counter()
    for grid, start, end in test_cases:
        baseline_bfs(grid, len(grid), len(grid[0]), start, end)
    baseline_time = time.perf_counter() - start_time
    
    speedup = baseline_time / opt_time if opt_time > 0 else 0
    
    print(f"\n{name}:")
    print(f"  Cases: {len(test_cases)}, Total cells: {total_cells:,}")
    print(f"  Optimized: {opt_time*1000:.2f}ms")
    print(f"  Baseline:  {baseline_time*1000:.2f}ms")
    print(f"  Speedup:   {speedup:.2f}x")
    
    return opt_time, baseline_time


def main():
    print("=" * 60)
    print("Maze Solver Benchmark")
    print("=" * 60)
    
    random.seed(42)
    
    # Scenario 1: 64 medium mazes with random walls (worst case per spec)
    print("\n[1] 64x 60x60 random walls (30% density)")
    test_cases = []
    for _ in range(64):
        grid, start, end = generate_random_maze(60, 60, 0.3)
        test_cases.append((grid, start, end))
    t1_opt, t1_base = benchmark_scenario("64x 60x60 random", test_cases)
    
    # Scenario 2: Large open mazes
    print("\n[2] 19x 120x120 open grids")
    test_cases = []
    for _ in range(19):
        grid, start, end = generate_open_maze(120, 120)
        test_cases.append((grid, start, end))
    t2_opt, t2_base = benchmark_scenario("19x 120x120 open", test_cases)
    
    # Scenario 3: Serpentine corridors
    print("\n[3] 32x 60x60 serpentine corridors")
    test_cases = []
    for _ in range(32):
        grid, start, end = generate_serpentine(60, 60)
        test_cases.append((grid, start, end))
    t3_opt, t3_base = benchmark_scenario("32x serpentine", test_cases)
    
    # Scenario 4: Mix of sizes
    print("\n[4] Mixed sizes (64 total, ~250k cells)")
    test_cases = []
    random.seed(42)
    
    # Add some large ones
    for _ in range(10):
        grid, start, end = generate_random_maze(120, 120, 0.25)
        test_cases.append((grid, start, end))
    
    # Add medium ones
    for _ in range(30):
        grid, start, end = generate_random_maze(60, 60, 0.3)
        test_cases.append((grid, start, end))
    
    # Add small ones
    for _ in range(24):
        R = random.randint(10, 30)
        C = random.randint(10, 30)
        grid, start, end = generate_random_maze(R, C, 0.3)
        test_cases.append((grid, start, end))
    
    t4_opt, t4_base = benchmark_scenario("Mixed batch", test_cases)
    
    # Overall summary
    total_opt = t1_opt + t2_opt + t3_opt + t4_opt
    total_base = t1_base + t2_base + t3_base + t4_base
    
    print("\n" + "=" * 60)
    print("OVERALL PERFORMANCE")
    print("=" * 60)
    print(f"Total optimized time: {total_opt*1000:.2f}ms")
    print(f"Total baseline time:  {total_base*1000:.2f}ms")
    print(f"Overall speedup:      {total_base/total_opt:.2f}x")
    print(f"\nEstimated grader time (12 tests @ 250k cells): {total_opt/4*12*1000:.0f}ms")
    print("=" * 60)


if __name__ == '__main__':
    main()
