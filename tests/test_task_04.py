"""Task 04 tests (Point Coloring - Iterative Improvement).

Run from the repo root:   pytest tests/test_task_04.py -v -s
"""
import random
from collections import defaultdict, namedtuple

import pytest

from eed461.tasks.task_04_point_coloring import colorPoints, color_points_with_steps


def is_valid(points, colors):
    # +1 for black, -1 for white on every vertical (same x) and horizontal (same y) line
    total = defaultdict(int)
    for (x, y), c in zip(points, colors):
        d = 1 if c == "B" else -1
        total[("x", x)] += d
        total[("y", y)] += d
    return all(abs(v) <= 1 for v in total.values())


def run_case(title, points):
    colors, steps = color_points_with_steps(len(points), points)
    valid = is_valid(points, colors)
    print()
    print(title)
    print("  n      =", len(points))
    print("  points =", points)
    print("  colors =", "".join(colors))
    print("  steps  =", steps)
    print("  valid  =", valid)
    assert len(colors) == len(points)
    assert all(c in ("B", "W") for c in colors)
    assert valid


def test_task_04_normal_case():
    run_case("Test 1: example from the task", [(0, 0), (1, 0), (0, 1), (1, 2)])
    run_case("Test 2: 6 points forming one cycle",
             [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (0, 2)])


def test_task_04_third_case():
    run_case("Test 3: 3x3 full grid", [(x, y) for x in range(3) for y in range(3)])


def test_task_04_boundary_case():
    run_case("Test 4: all on one horizontal line", [(i, 5) for i in range(7)])


def test_task_04_extra_edge_cases():
    for pts in ([], [(3, 4)], [(2, j) for j in range(6)]):
        colors = colorPoints(len(pts), pts)
        assert len(colors) == len(pts)
        assert is_valid(pts, colors)


def test_task_04_many_random_inputs():
    random.seed(7)
    for _ in range(200):
        size = random.randint(1, 8)
        cells = [(x, y) for x in range(size) for y in range(size)]
        pts = random.sample(cells, random.randint(1, size * size))
        assert is_valid(pts, colorPoints(len(pts), pts))


def test_task_04_accepts_cell_like_objects():
    Cell = namedtuple("Cell", ["x", "y"])
    pts = [Cell(0, 0), Cell(1, 0), Cell(0, 1), Cell(1, 2)]
    colors = colorPoints(len(pts), pts)
    assert is_valid([(p.x, p.y) for p in pts], colors)


def test_task_04_rejects_bad_input():
    with pytest.raises(ValueError):
        colorPoints(3, [(0, 0), (1, 1)])
    with pytest.raises(ValueError):
        colorPoints(2, [(0, 0), (0, 0)])
