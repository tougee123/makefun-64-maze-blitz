"""64-Maze Blitz solver: bidirectional BFS on a flat wall-padded grid.

Reads the single .in file in MAKEFUN_INPUT_DIR (fallback /input) and writes
answers to the matching .out file in MAKEFUN_OUTPUT_DIR (fallback /output).
"""
import os
import sys

WALL = 35  # '#'


def solve_maze(rows, R, C):
    """rows: list of bytes, each length C. Returns fewest steps or -1."""
    W = C + 2
    border = b"#" * W
    grid = bytearray(border)
    start = goal = -1
    for r, row in enumerate(rows):
        base = len(grid) + 1
        s = row.find(83)  # 'S'
        if s >= 0:
            start = base + s
        e = row.find(69)  # 'E'
        if e >= 0:
            goal = base + e
        grid += b"#"
        grid += row
        grid += b"#"
    grid += border
    n = len(grid)
    da = [-1] * n
    db = [-1] * n
    da[start] = 0
    db[goal] = 0
    fa = [start]
    fb = [goal]
    la = lb = 0
    best = -1
    g = grid
    while fa and fb:
        if best >= 0 and la + lb >= best:
            break
        if len(fa) <= len(fb):
            la += 1
            nxt = []
            ap = nxt.append
            for cell in fa:
                for nb in (cell - 1, cell + 1, cell - W, cell + W):
                    if g[nb] != WALL and da[nb] < 0:
                        other = db[nb]
                        if other >= 0:
                            total = la + other
                            if best < 0 or total < best:
                                best = total
                        da[nb] = la
                        ap(nb)
            fa = nxt
        else:
            lb += 1
            nxt = []
            ap = nxt.append
            for cell in fb:
                for nb in (cell - 1, cell + 1, cell - W, cell + W):
                    if g[nb] != WALL and db[nb] < 0:
                        other = da[nb]
                        if other >= 0:
                            total = lb + other
                            if best < 0 or total < best:
                                best = total
                        db[nb] = lb
                        ap(nb)
            fb = nxt
    return best


def solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        rc = lines[idx].split()
        idx += 1
        R = int(rc[0])
        C = int(rc[1])
        rows = lines[idx:idx + R]
        idx += R
        out.append(str(solve_maze(rows, R, C)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
