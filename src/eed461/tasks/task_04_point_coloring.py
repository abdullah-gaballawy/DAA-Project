"""Task 04 - Point Coloring (Iterative Improvement)"""
from collections import defaultdict


def get_xy(p):
    # works with (x, y) tuples and with Cell objects
    if hasattr(p, "x"):
        return p.x, p.y
    return p[0], p[1]


def build_pairs(coords):
    by_x, by_y = defaultdict(list), defaultdict(list)
    for i, (x, y) in enumerate(coords):
        by_x[x].append(i)
        by_y[y].append(i)

    pairs = []
    for ids in by_x.values():
        ids.sort(key=lambda i: coords[i][1])
        for k in range(0, len(ids) - 1, 2):
            pairs.append((ids[k], ids[k + 1]))
    for ids in by_y.values():
        ids.sort(key=lambda i: coords[i][0])
        for k in range(0, len(ids) - 1, 2):
            pairs.append((ids[k], ids[k + 1]))
    return pairs


def find_bad_edge(pairs, colors):
    for a, b in pairs:
        if colors[a] == colors[b]:
            return a, b
    return None


def improve(adj, colors, u, v):
    # flip v and the points after it until the next bad pair
    chain = [v]
    prev, cur = u, v
    while True:
        others = [w for w in adj[cur] if w != prev]
        if not others:
            break
        nxt = others[0]
        if colors[cur] == colors[nxt]:
            break
        chain.append(nxt)
        prev, cur = cur, nxt
    for i in chain:
        colors[i] = "W" if colors[i] == "B" else "B"


def color_points_with_steps(n, points):
    if len(points) != n:
        raise ValueError("n must equal the number of points")
    coords = [get_xy(p) for p in points]
    if len(set(coords)) != n:
        raise ValueError("points must be distinct")

    pairs = build_pairs(coords)
    adj = [[] for _ in range(n)]
    for a, b in pairs:
        adj[a].append(b)
        adj[b].append(a)

    colors = ["B"] * n
    steps = 0
    bad = find_bad_edge(pairs, colors)
    while bad:
        improve(adj, colors, bad[0], bad[1])
        steps += 1
        bad = find_bad_edge(pairs, colors)
    return colors, steps


def colorPoints(n, points):
    return color_points_with_steps(n, points)[0]
