"""Task 08 solver acceptance tests. Replace with REAL assertions after implementation."""
import pytest
from eed461.tasks.task_08_colored_tromino import tileTromino

def validate_tiling(n, missingRow, missingCol):
    tiles = tileTromino(n, missingRow, missingCol)

    N = 2 ** n

    # Expected number of trominoes
    expected_tiles = (N * N - 1) // 3

    assert len(tiles) == expected_tiles

    covered_cells = []

    for tile in tiles:

        # Every tromino must contain exactly 3 cells
        assert len(tile) == 3

        # No duplicated cells inside a tromino
        assert len(set(tile)) == 3

        rows = [cell[0] for cell in tile]
        cols = [cell[1] for cell in tile]

        # All cells must be inside the board
        for r, c in tile:
            assert 0 <= r < N
            assert 0 <= c < N

        # An L-shaped tromino must fit inside a 2x2 square
        assert max(rows) - min(rows) == 1
        assert max(cols) - min(cols) == 1

        covered_cells.extend(tile)

    # No cell can be covered more than once
    assert len(covered_cells) == len(set(covered_cells))

    # Missing cell must not be covered
    assert (missingRow, missingCol) not in covered_cells

    # Every other board cell must be covered
    expected_cells = {
        (r, c)
        for r in range(N)
        for c in range(N)
        if (r, c) != (missingRow, missingCol)
    }

    assert set(covered_cells) == expected_cells


def test_task_08_normal_case():
    # 4x4 board, missing cell at (0, 0)
    validate_tiling(2, 0, 0)


def test_task_08_boundary_case():
    # 8x8 board, missing cell at bottom-right corner
    validate_tiling(3, 7, 7)


def test_task_08_third_case():
    # 16x16 board, missing cell at (15, 15)
    validate_tiling(4, 15, 15)

