#!/usr/bin/env python3
"""Ultra-optimized maze solver with minimal overhead BFS."""

import os


def solve_maze(grid, R, C, start, end):
    """Solve maze using bidirectional BFS."""
    if start == end:
        return 0
    
    # Build flat grid with byte values
    grid_data = bytearray(R * C)
    pos = 0
    for row in grid:
        for ch in row:
            grid_data[pos] = ord(ch) if isinstance(ch, str) else ch
            pos += 1
    
    s_idx = start[0] * C + start[1]
    e_idx = end[0] * C + end[1]
    
    # Single visited array: 0=unvisited, +dist=forward, -dist=backward
    # Using +1 offset so dist 0 becomes 1
    visited = [0] * (R * C)
    visited[s_idx] = 1
    visited[e_idx] = -1
    
    # Pre-allocate buffers
    fwd_buf = [0] * (R * C)
    bwd_buf = [0] * (R * C)
    fwd_buf[0] = s_idx
    bwd_buf[0] = e_idx
    
    fwd_start, fwd_end = 0, 1
    bwd_start, bwd_end = 0, 1
    
    wall = 35  # ord('#')
    
    while fwd_start < fwd_end or bwd_start < bwd_end:
        # Expand forward
        nf = fwd_end
        for i in range(fwd_start, fwd_end):
            p = fwd_buf[i]
            d = visited[p]
            r, c = divmod(p, C)
            
            # Check 4 neighbors
            if r > 0:
                np = p - C
                if grid_data[np] != wall:
                    v = visited[np]
                    if v < 0:
                        return d - v - 1
                    if v == 0:
                        visited[np] = d + 1
                        fwd_buf[nf] = np
                        nf += 1
            
            if r < R - 1:
                np = p + C
                if grid_data[np] != wall:
                    v = visited[np]
                    if v < 0:
                        return d - v - 1
                    if v == 0:
                        visited[np] = d + 1
                        fwd_buf[nf] = np
                        nf += 1
            
            if c > 0:
                np = p - 1
                if grid_data[np] != wall:
                    v = visited[np]
                    if v < 0:
                        return d - v - 1
                    if v == 0:
                        visited[np] = d + 1
                        fwd_buf[nf] = np
                        nf += 1
            
            if c < C - 1:
                np = p + 1
                if grid_data[np] != wall:
                    v = visited[np]
                    if v < 0:
                        return d - v - 1
                    if v == 0:
                        visited[np] = d + 1
                        fwd_buf[nf] = np
                        nf += 1
        
        fwd_start, fwd_end = fwd_end, nf
        
        # Expand backward
        nb = bwd_end
        for i in range(bwd_start, bwd_end):
            p = bwd_buf[i]
            d = visited[p]
            r, c = divmod(p, C)
            
            if r > 0:
                np = p - C
                if grid_data[np] != wall:
                    v = visited[np]
                    if v > 0:
                        return v - d - 1
                    if v == 0:
                        visited[np] = d - 1
                        bwd_buf[nb] = np
                        nb += 1
            
            if r < R - 1:
                np = p + C
                if grid_data[np] != wall:
                    v = visited[np]
                    if v > 0:
                        return v - d - 1
                    if v == 0:
                        visited[np] = d - 1
                        bwd_buf[nb] = np
                        nb += 1
            
            if c > 0:
                np = p - 1
                if grid_data[np] != wall:
                    v = visited[np]
                    if v > 0:
                        return v - d - 1
                    if v == 0:
                        visited[np] = d - 1
                        bwd_buf[nb] = np
                        nb += 1
            
            if c < C - 1:
                np = p + 1
                if grid_data[np] != wall:
                    v = visited[np]
                    if v > 0:
                        return v - d - 1
                    if v == 0:
                        visited[np] = d - 1
                        bwd_buf[nb] = np
                        nb += 1
        
        bwd_start, bwd_end = bwd_end, nb
    
    return -1


def main():
    # Check if /input directory exists (grader environment)
    input_dir = '/input'
    output_dir = '/output'
    
    if os.path.isdir(input_dir):
        # Production mode: read from /input directory
        input_files = [f for f in os.listdir(input_dir) if f.endswith('.in')]
        if not input_files:
            return
        
        input_file = os.path.join(input_dir, input_files[0])
        output_file = os.path.join(output_dir, input_files[0].replace('.in', '.out'))
        
        with open(input_file, 'r') as f:
            data = f.read()
        
        # Fast parsing
        lines = data.split('\n')
        idx = 0
        T = int(lines[idx])
        idx += 1
        
        results = []
        for _ in range(T):
            parts = lines[idx].split()
            R, C = int(parts[0]), int(parts[1])
            idx += 1
            
            grid = lines[idx:idx+R]
            
            # Find S and E quickly
            start = end = None
            for r in range(R):
                row = grid[r]
                s_pos = row.find('S')
                if s_pos >= 0:
                    start = (r, s_pos)
                e_pos = row.find('E')
                if e_pos >= 0:
                    end = (r, e_pos)
            
            idx += R
            result = solve_maze(grid, R, C, start, end)
            results.append(str(result))
        
        os.makedirs(output_dir, exist_ok=True)
        with open(output_file, 'w') as f:
            f.write('\n'.join(results) + '\n')
    
    else:
        # Test mode: read from stdin
        import sys
        data = sys.stdin.read()
        lines = data.split('\n')
        idx = 0
        T = int(lines[idx])
        idx += 1
        
        for _ in range(T):
            parts = lines[idx].split()
            R, C = int(parts[0]), int(parts[1])
            idx += 1
            
            grid = lines[idx:idx+R]
            
            # Find S and E quickly
            start = end = None
            for r in range(R):
                row = grid[r]
                s_pos = row.find('S')
                if s_pos >= 0:
                    start = (r, s_pos)
                e_pos = row.find('E')
                if e_pos >= 0:
                    end = (r, e_pos)
            
            idx += R
            result = solve_maze(grid, R, C, start, end)
            print(result)


if __name__ == '__main__':
    main()
