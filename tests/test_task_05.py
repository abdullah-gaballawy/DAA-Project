import pytest
from eed461.tasks.task_05_knights import seatKnights
from eed461.validators import validate_knight_seating


@pytest.mark.parametrize('matrix', [
    ['011','101','110'],
    ['0110','1011','1101','0110'],
    ['01111','10110','11011','11101','10110'],
])
def test_cpp_demo_examples(matrix):
    friends = [[c == '1' for c in row] for row in matrix]
    assert validate_knight_seating(friends, seatKnights(len(friends), friends))


def test_no_cycle():
    f = [[False, True, False], [True, False, True], [False, True, False]]
    assert seatKnights(3, f) == []
