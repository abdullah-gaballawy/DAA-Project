"""Task 02 - Domino Tiling.
Required technique: Brute Force (Backtracking).
"""

from eed461.models import Cell, Domino


def tileDominoes(
    n: int, missing1: Cell, missing2: Cell
) -> tuple[bool, list[Domino]]:
    """
    Find a valid domino tiling using brute-force backtracking.

    Returns:
        (True, dominoes) if a valid tiling exists.
        (False, []) otherwise.

    Time Complexity: O(2^(n*n)) upper bound.
    Space Complexity: O(n*n) for the board and recursion.
    """

    # Validate board size
    if not isinstance(n, int) or not 2 <= n <= 8:
        return False, []

    # Validate missing cells
    for cell in (missing1, missing2):
        if (
            not isinstance(cell, tuple)
            or len(cell) != 2
            or not all(isinstance(x, int) for x in cell)
            or not (0 <= cell[0] < n and 0 <= cell[1] < n)
        ):
            return False, []

    if missing1 == missing2:
        return False, []

    # Missing squares must have opposite colors
    if (sum(missing1) % 2) == (sum(missing2) % 2):
        return False, []

    # Create the board
    board = [[False for _ in range(n)] for _ in range(n)]

    r1, c1 = missing1
    r2, c2 = missing2

    board[r1][c1] = True
    board[r2][c2] = True

    dominoes = []

    def find_first_empty():
        for row in range(n):
            for col in range(n):
                if not board[row][col]:
                    return row, col
        return None

    def solve():
        cell = find_first_empty()

        # All cells are covered
        if cell is None:
            return True

        row, col = cell

        # Try placing the domino horizontally and vertically
        directions = [(0, 1), (1, 0)]

        for dr, dc in directions:
            nr = row + dr
            nc = col + dc

            if nr < n and nc < n and not board[nr][nc]:
                # Place domino
                board[row][col] = True
                board[nr][nc] = True

                dominoes.append(((row, col), (nr, nc)))

                if solve():
                    return True

                # Backtrack: remove the domino
                dominoes.pop()
                board[row][col] = False
                board[nr][nc] = False

        return False

    if solve():
        return True, dominoes

    return False, []