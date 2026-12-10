from eed461.tasks.task_02_domino_tiling import tileDominoes


def check_valid_tiling(n, missing1, missing2, dominoes):
    covered = set()

    for domino in dominoes:
        cell1, cell2 = domino

        r1, c1 = cell1
        r2, c2 = cell2

        # Check that cells are inside the board
        assert 0 <= r1 < n and 0 <= c1 < n
        assert 0 <= r2 < n and 0 <= c2 < n

        # Check that the two cells are adjacent
        assert abs(r1 - r2) + abs(c1 - c2) == 1

        # Check that no cell is covered twice
        assert cell1 not in covered
        assert cell2 not in covered

        covered.add(cell1)
        covered.add(cell2)

    # Missing cells must not be covered
    assert missing1 not in covered
    assert missing2 not in covered

    # All other cells must be covered
    expected = {
        (r, c)
        for r in range(n)
        for c in range(n)
        if (r, c) not in (missing1, missing2)
    }

    assert covered == expected


def test_task_02_normal_case():
    n = 4
    missing1 = (0, 0)
    missing2 = (3, 2)

    possible, dominoes = tileDominoes(n, missing1, missing2)

    assert possible is True
    assert len(dominoes) == 7
    check_valid_tiling(n, missing1, missing2, dominoes)


def test_task_02_boundary_case():
    n = 2
    missing1 = (0, 0)
    missing2 = (0, 1)

    possible, dominoes = tileDominoes(n, missing1, missing2)

    assert possible is True
    assert len(dominoes) == 1
    check_valid_tiling(n, missing1, missing2, dominoes)


def test_task_02_third_case():
    n = 3
    missing1 = (0, 0)
    missing2 = (0, 1)

    possible, dominoes = tileDominoes(n, missing1, missing2)

    assert possible is False
    assert dominoes == []