import pytest
from eed461.models import Tromino
from eed461.tasks.task_08_colored_tromino import tileTromino
from eed461.validators import validate_trominoes


@pytest.mark.parametrize('n,row,col', [(2,0,0),(2,3,3),(3,2,5),(3,7,7),(4,15,15)])
def test_valid_tiling(n, row, col):
    tiles = tileTromino(n, row, col)
    assert len(tiles) == (4**n - 1) // 3
    assert all(len(t.cells) == 3 and type(t.color) is int and 0 <= t.color < 3 for t in tiles)
    # Convert the branch's numeric-color namedtuple to the shared verifier's API.
    normalized = [Tromino(tuple(t.cells), 'ABC'[t.color]) for t in tiles]
    assert validate_trominoes(n, (row,col), normalized)


def test_all_holes_on_small_board():
    for row in range(4):
        for col in range(4):
            tiles = tileTromino(2, row, col)
            assert all(type(t.color) is int and 0 <= t.color < 3 for t in tiles)
            assert validate_trominoes(2, (row,col), [Tromino(tuple(t.cells), 'ABC'[t.color]) for t in tiles])
