"""Task 06 solver acceptance tests."""
from itertools import combinations

from eed461.models import Toothpick
from eed461.tasks.task_06_killing_squares import breakAllSquares
from eed461.validators import validate_broken_squares


def all_toothpicks(n):
    return ([Toothpick('H', r, c) for r in range(n + 1) for c in range(n)] +
            [Toothpick('V', r, c) for r in range(n) for c in range(n + 1)])


def brute_force_min(n):
    picks = all_toothpicks(n)
    for size in range(len(picks) + 1):
        for combo in combinations(picks, size):
            if validate_broken_squares(n, list(combo)):
                return size


def test_task_06_normal_case():
    # n = 3: every square broken, and 6 is the true minimum (brute force)
    result = breakAllSquares(3)
    assert validate_broken_squares(3, result)
    assert len(result) == 6 == brute_force_min(3)


def test_task_06_boundary_case():
    # n = 1: one toothpick breaks the only square; n <= 0: nothing to remove
    result = breakAllSquares(1)
    assert validate_broken_squares(1, result)
    assert len(result) == 1
    assert breakAllSquares(0) == []
    assert breakAllSquares(-3) == []


def test_task_06_third_case():
    # n = 2 and n = 4: valid, minimal, and no toothpick is wasted
    assert len(breakAllSquares(2)) == 3 == brute_force_min(2)
    result = breakAllSquares(4)
    assert validate_broken_squares(4, result)
    assert len(result) == 9
    for t in result:
        assert not validate_broken_squares(4, [x for x in result if x != t])
