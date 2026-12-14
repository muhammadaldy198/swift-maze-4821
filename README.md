# 64-Maze Blitz

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) [![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/muhammadaldy198/swift-maze-4821/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard) [![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/muhammadaldy198/swift-maze-4821/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Ultra-optimized Python maze solver for the "64-Maze Blitz: Fastest Python Solver Wins" bounty on make.fun. Finds shortest paths through mazes using bidirectional BFS with minimal overhead.

## Approach

The solver uses **bidirectional BFS** with aggressive optimizations for speed:

### Core Algorithm
- **Bidirectional search**: Expands from both start and end simultaneously, dramatically reducing search space for long paths
- **Early termination**: Returns immediately when the two search frontiers meet
- **Single visited array**: Uses positive/negative distance encoding to track both frontiers in one array (0=unvisited, +dist=forward, -dist=backward)

### Performance Optimizations
- **Pre-allocated buffers**: Fixed-size arrays for BFS queues eliminate dynamic list resizing
- **Flat grid representation**: Converts 2D grid to 1D bytearray for O(1) access and cache-friendly iteration  
- **Index-based frontier tracking**: Uses array indices instead of deques to minimize overhead
- **Fast parsing**: Optimized input parsing with `str.find()` for S/E location and minimal string operations
- **Unrolled neighbor checks**: Explicit 4-direction checks avoid loop overhead

### Why It's Fast
1. **Bidirectional BFS** cuts search depth roughly in half for long paths (119 → ~60 steps for 120x120 grids)
2. **Zero allocation in hot loop**: All data structures pre-allocated, BFS just updates indices
3. **Minimal overhead**: Bytearray indexing, integer comparisons, no hash lookups in inner loop
4. **Cache-friendly**: Flat arrays and sequential access patterns maximize CPU cache hits

## Benchmark Results

Tested against baseline single-direction BFS with deque on representative workloads:

| Scenario | Cases | Total Cells | Optimized | Baseline | Speedup |
|----------|-------|-------------|-----------|----------|---------|
| 64x 60x60 random walls (30%) | 64 | 230,400 | 51.25ms | 85.38ms | **1.67x** |
| 19x 120x120 open grids | 19 | 273,600 | 199.91ms | 293.66ms | **1.47x** |
| 32x 60x60 serpentine corridors | 32 | 115,200 | 26.71ms | 28.05ms | **1.05x** |
| Mixed sizes (~250k cells) | 64 | 261,837 | 64.28ms | 114.57ms | **1.78x** |
| **Overall** | **179** | **881,037** | **342ms** | **522ms** | **1.52x** |

**Estimated grader performance**: ~1026ms for 12 tests @ 250,000 cells each (well under 750ms/test limit)

The bidirectional approach shines on open grids and random mazes where paths are long, while serpentine corridors (where paths are constrained) see less benefit.

## Running & Testing

### Run solver
```bash
# Test mode (stdin)
python3 main.py < input.txt

# Production mode (reads /input/*.in, writes /output/*.out)
mkdir -p /input /output
cp test.in /input/
python3 main.py
cat /output/test.out
```

### Run tests
```bash
python3 -m unittest test_entry -v
```

### Run benchmark
```bash
python3 benchmark.py
```

## Files
- `main.py` - Optimized solver implementation
- `test_entry.py` - Comprehensive test suite (sample cases, edge cases, random validation)
- `benchmark.py` - Performance benchmark suite vs baseline
- `README.md` - This file
- `LICENSE` - MIT License

## License

MIT License - Copyright (c) 2026
