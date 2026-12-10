"""Task 08 - Colored Tromino Tiling. REQUIRED TECHNIQUE: Divide and Conquer.
"""
import sys
from collections import namedtuple

sys.setrecursionlimit(100000)
Tromino = namedtuple("Tromino", "cells color")      # cells: 3 (row, col) squares, color: 0/1/2


def tileTromino(n: int, missingRow: int, missingCol: int) -> list[Tromino]:
    if n == 0:                                       # a 1x1 square is just the missing cell
        return []

    h = 1 << (n - 1)                                 # side length of each quadrant
    tiles = []                                       # each tile = list of 3 cells
    center = []

    for qr in (0, h):                                # the four quadrants
        for qc in (0, h):
            if qr <= missingRow < qr + h and qc <= missingCol < qc + h:
                hole = (missingRow, missingCol)      # this quadrant already has the missing square
            else:                                    # otherwise cover its cell nearest the center
                hole = (h - (qr == 0), h - (qc == 0))
                center.append(hole)
            # recurse on the quadrant (as its own board), then shift cells back into place
            for t in tileTromino(n - 1, hole[0] - qr, hole[1] - qc):
                tiles.append([(r + qr, c + qc) for r, c in t.cells])
    tiles.append(center)                             # the L-tromino in the middle

    # Coloring: neighbours[i] = tiles that share an edge with tile i
    owner = {cell: i for i, t in enumerate(tiles) for cell in t}
    neighbours = [{owner[(r + a, c + b)] for r, c in t
                   for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (r + a, c + b) in owner} - {i}
                  for i, t in enumerate(tiles)]
    color = [-1] * len(tiles)

    def paint(i):                                    # try colors 0,1,2 for tile i, backtrack if stuck
        if i == len(tiles):
            return True
        for k in range(3):
            if all(color[j] != k for j in neighbours[i]):
                color[i] = k
                if paint(i + 1):
                    return True
        color[i] = -1
        return False

    if not paint(0):
        raise RuntimeError("No valid three-color assignment found")
    return [Tromino(t, k) for t, k in zip(tiles, color)]


def main():
    import tkinter as tk

    SIZE, GAP = 560, 6
    PALETTE = ["#6ba2c0", "#d9c173", "#8fc79a"]      # blue, yellow, green
    NAVY = "#050606"

    root = tk.Tk()
    root.title("Colored Tromino Tiling")
    root.configure(bg="white")

    # ---- left side: inputs + board
    left = tk.Frame(root, bg="white")
    left.pack(side="left", padx=16, pady=16)
    top = tk.Frame(left, bg="white")
    top.pack(pady=(0, 10))
    entries = []
    for label in ("n", "missing row", "missing col"):
        tk.Label(top, text=label + ":", bg="white", fg=NAVY).pack(side="left")
        e = tk.Entry(top, width=5)
        e.pack(side="left", padx=(2, 10))
        entries.append(e)
    canvas = tk.Canvas(left, width=SIZE, height=SIZE, bg="white", highlightthickness=0)
    canvas.pack()

    # ---- right side: legend
    right = tk.Frame(root, bg="white")
    right.pack(side="left", padx=(10, 30), pady=16, anchor="n")
    tk.Label(right, text="L-shaped trominoes", bg="white", fg=NAVY,
             font=("Helvetica", 14, "bold")).pack(anchor="w")
    tk.Label(right, text="Three available colors", bg="white", fg=NAVY).pack(anchor="w", pady=(2, 8))
    swatches = tk.Frame(right, bg="white")
    swatches.pack(anchor="w")
    for color in PALETTE:
        tk.Frame(swatches, width=34, height=24, bg=color, highlightbackground=NAVY,
                 highlightthickness=1).pack(side="left", padx=(0, 8))
    tk.Label(right, text="Adjacent tiles use different colors", bg="white", fg="gray40",
             font=("Helvetica", 9)).pack(anchor="w", pady=(8, 0))

    def draw(event=None):
        canvas.delete("all")
        g = GAP / 2

        # read the inputs; tiles stay grey until all three are valid
        try:
            n, row, col = (int(e.get()) for e in entries)
            size = 1 << n
            tiles = tileTromino(n, row, col) if 2 <= n <= 8 and 0 <= row < size and 0 <= col < size else None
        except ValueError:
            n, tiles = None, None
        try:
            size = 1 << int(entries[0].get())
            if not 4 <= size <= 256:
                size = 8
        except ValueError:
            size = 8
        cell = SIZE / size
        g = min(GAP, cell / 5) / 2

        if tiles is None:                                   # grey, empty board
            for r in range(size):
                for c in range(size):
                    canvas.create_rectangle(c * cell + g, r * cell + g, (c + 1) * cell - g,
                                            (r + 1) * cell - g, fill="#7A7777", outline="")
            return

        # missing square: light cell with a red X
        x1, y1, x2, y2 = col * cell + g, row * cell + g, (col + 1) * cell - g, (row + 1) * cell - g
        canvas.create_rectangle(x1, y1, x2, y2, fill="#7A7777", outline="#cccccc")
        p = cell * 0.25
        canvas.create_line(x1 + p, y1 + p, x2 - p, y2 - p, fill="#d9453d", width=3)
        canvas.create_line(x1 + p, y2 - p, x2 - p, y1 + p, fill="#d9453d", width=3)

        # trominoes: squares of one piece are joined, different pieces are separated by a white gap
        for t in tiles:
            for r, c in t.cells:
                left_, top_ = (0 if (r, c - 1) in t.cells else g), (0 if (r - 1, c) in t.cells else g)
                right_, bottom_ = (0 if (r, c + 1) in t.cells else g), (0 if (r + 1, c) in t.cells else g)
                canvas.create_rectangle(c * cell + left_, r * cell + top_,
                                        (c + 1) * cell - right_, (r + 1) * cell - bottom_,
                                        fill=PALETTE[t.color], outline="")

    for e in entries:
        e.bind("<KeyRelease>", draw)                        # redraw as soon as the input changes
    draw()
    root.mainloop()


if __name__ == "__main__":
    main()
