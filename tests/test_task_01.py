from itertools import product
import pytest
from eed461.tasks.task_01_coin_removal import removeCoins
from eed461.validators import validate_coin_sequence


@pytest.mark.parametrize('row,expected', [('H', True), ('T', False), ('HTHHT', True), ('HH', False)])
def test_examples(row, expected):
    possible, order = removeCoins(len(row), list(row))
    assert possible == expected
    assert validate_coin_sequence(list(row), order) if possible else order == []


def test_exhaustive_small_rows():
    for n in range(1, 10):
        for row in product('HT', repeat=n):
            possible, order = removeCoins(n, list(row))
            assert possible == (row.count('H') % 2 == 1)
            assert validate_coin_sequence(list(row), order) if possible else order == []


def test_invalid_row():
    with pytest.raises(ValueError):
        removeCoins(1, ['X'])
