# 64-Maze Blitz solver

Fastest-Python entry for the make.fun 64-Maze Blitz bounty: for each maze in
a batch, the fewest 4-directional steps from `S` to `E`, or `-1`.

## Approach

- Reads the single `.in` file from `MAKEFUN_INPUT_DIR` (fallback `/input`)
  and writes answers to the matching `.out` in `MAKEFUN_OUTPUT_DIR`
  (fallback `/output`), one integer per maze.
- Each maze is laid out as one flat `bytearray` padded with a wall border,
  so neighbour steps are plain `±1` / `±W` index arithmetic with no bounds
  checks and no row wrap-around.
- Bidirectional breadth-first search from `S` and `E` at once, always
  expanding the smaller frontier one level at a time and keeping the best
  meeting total; distances live in flat lists indexed by cell.
- Standard library only, single file, deterministic.

Validated against an independent BFS on 600 random mazes (0 mismatches) and
timed well inside the 0.75 s per-test cap at the 250,000-cell test bound.

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/tougee123/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/tougee123/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entered in the make.fun bounty [64-Maze Blitz](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).
